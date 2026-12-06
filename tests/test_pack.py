import hashlib
import importlib.util
import json
import posixpath
import re
import tempfile
import unittest
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("packer", ROOT / "scripts/pack.py")
packer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packer)


class PackageTests(unittest.TestCase):
    def test_every_archive_is_single_service_and_self_contained(self):
        with tempfile.TemporaryDirectory() as temporary:
            archives = packer.build_packages(temporary)
            self.assertEqual(len(archives), len(json.loads((ROOT / "services.json").read_text())))
            for archive in archives:
                with self.subTest(archive=archive.name), zipfile.ZipFile(archive) as bundle:
                    names = set(bundle.namelist())
                    roots = {name.split("/")[0] for name in names}
                    self.assertEqual(len(roots), 1)
                    root = roots.pop()
                    for required in ("LICENSE", "PRIVACY.md", "README.md", "GUIDE.md",
                                     "readme/README_zh_Hans.md", "assets/tutorial/source.json",
                                     "licenses/LibreChat-MIT.txt"):
                        self.assertIn(root + "/" + required, names)
                    self.assertIn("MIT License", bundle.read(root + "/LICENSE").decode())
                    self.assertEqual(len(json.loads(bundle.read(root + "/mcp.json"))["mcpServers"]), 1)
                    self.assertEqual(len([name for name in names if name.endswith("/plugin.json")]), 1)
                    for name in names:
                        self.assertFalse(name.endswith(".env"))
                        if not name.endswith(".md"):
                            continue
                        text = bundle.read(name).decode()
                        for target in re.findall(r"\]\(([^)]+)\)", text):
                            if urlsplit(target).scheme or target.startswith("#"):
                                continue
                            target = unquote(target.split("#", 1)[0])
                            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
                            self.assertTrue(resolved.startswith(root + "/"), (name, target))
                            self.assertIn(resolved, names, (name, target))
                    bundle.extractall(Path(temporary) / "installed")
                    installed = Path(temporary) / "installed" / root
                    self.assertTrue((installed / "plugin.json").is_file())
                    self.assertTrue((installed / "readme/README_zh_Hans.md").is_file())

    def test_acemusic_release_contains_one_versioned_archive_and_checksum(self):
        repository = "https://github.com/AceDataCloud/LibreChatPlugins"
        plugin_name = "acemusic-by-acedatacloud"
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            archive, = packer.build_packages(output, service_slug="acemusic")
            expected_version = json.loads((ROOT / "plugins/acemusic/plugin.json").read_text())["version"]
            self.assertEqual(archive.name, f"{plugin_name}-{expected_version}.zip")
            self.assertEqual({path.name for path in output.iterdir()}, {archive.name, "SHA256SUMS"})
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            self.assertEqual((output / "SHA256SUMS").read_text(), f"{digest}  {archive.name}\n")
            with zipfile.ZipFile(archive) as bundle:
                manifest = json.loads(bundle.read(f"{plugin_name}/plugin.json"))
                self.assertEqual(manifest["version"], expected_version)
                guide = bundle.read(f"{plugin_name}/GUIDE.md").decode()
                self.assertIn(f"{repository}/tree/v{expected_version}/plugins/acemusic", guide)
                self.assertIn(f"{repository}/releases/tag/v0.1.0", guide)

    def test_builds_are_reproducible_and_checksums_match(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            left = packer.build_packages(first)
            right = packer.build_packages(second)
            self.assertEqual([p.name for p in left], [p.name for p in right])
            for a, b in zip(left, right):
                self.assertEqual(a.read_bytes(), b.read_bytes())
            for line in (Path(first) / "SHA256SUMS").read_text().splitlines():
                expected, filename = line.split("  ", 1)
                self.assertEqual(hashlib.sha256((Path(first) / filename).read_bytes()).hexdigest(), expected)

    def test_media_and_search_candidates_keep_independent_artwork_and_skills(self):
        expected = {"veo", "google-search", "seedream", "wan"}
        icons = set()
        with tempfile.TemporaryDirectory() as output:
            archives = packer.build_packages(output)
            for archive in archives:
                service, _, version = archive.stem.partition("-by-acedatacloud-")
                if service not in expected:
                    continue
                with self.subTest(service=service), zipfile.ZipFile(archive) as bundle:
                    identifier = f"{service}-by-acedatacloud"
                    manifest = json.loads((ROOT / "plugins" / service / "plugin.json").read_text())
                    self.assertEqual(version, manifest["version"])
                    artwork = bundle.read(f"{identifier}/assets/product-art.png")
                    self.assertTrue(artwork.startswith(b"\x89PNG\r\n\x1a\n"))
                    icons.add(artwork)
                    skill = bundle.read(f"{identifier}/skills/{identifier}/SKILL.md").decode()
                    self.assertIn(f"\nname: {identifier}\n", skill)
                    if service == "google-search":
                        self.assertIn("serp_google_search", skill)
                        self.assertNotIn("get_task", skill)
                    else:
                        self.assertIn(f"{service}_get_task", skill)
        self.assertEqual(len(icons), len(expected))
