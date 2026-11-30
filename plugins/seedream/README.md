# Seedream by Ace Data Cloud

![Seedream product artwork](assets/product-art.png)

Generate, edit, or decompose Seedream images and retrieve the original task.

[简体中文](README.zh-CN.md) · [Installation and authentication](../../README.md)

Place the standalone `seedream-by-acedatacloud` folder under the administrator's LibreChat `plugin/` directory, then restart the host. Connect that service in LibreChat's MCP settings with your Ace account. The package carries an HTTPS server URL and a single Skill. OAuth and access to service tools are configured by the host and user's account.

Read `seedream_list_models` and `seedream_list_sizes` to check allowed options. Choose `seedream_generate_image`, `seedream_edit_image`, or `seedream_decompose_image` for the requested operation. Use authorized inputs and confirm paid creation. Keep the original result task ID for `seedream_get_task`. Preserve layer information when decomposition returns it.

This author candidate's artwork appears in this guide and its archive. [Existing MCP project](https://github.com/AceDataCloud/SeedreamMCP) · [Current pricing](https://platform.acedata.cloud/services/seedream?utm_source=librechat&utm_medium=referral&utm_campaign=evergreen)
