# Wan by Ace Data Cloud

![Wan product artwork](assets/product-art.png)

Create Wan videos with text, authorized frames, or references and retrieve results by original task ID.

[简体中文](README.zh-CN.md) · [Installation and authentication](../../README.md)

Place the standalone `wan-by-acedatacloud` folder under the administrator's LibreChat `plugin/` directory, then restart the host. Connect that service in LibreChat's MCP settings with your Ace account. The package carries an HTTPS server URL and a single Skill. OAuth and access to service tools are configured by the host and user's account.

Use `wan_list_models` and `wan_list_resolutions` to check available settings. Choose `wan_generate_video`, `wan_generate_video_from_image`, or `wan_generate_video_all_in_one` to match the requested inputs, after explicit user authorization. Retain the returned ID and use `wan_get_task` to recover the same task.

This author candidate's artwork appears in this guide and its archive. [Existing MCP project](https://github.com/AceDataCloud/WanMCP) · [Current pricing](https://platform.acedata.cloud/services/wan?utm_source=librechat&utm_medium=referral&utm_campaign=evergreen)
