# Veo by Ace Data Cloud

![Veo product artwork](assets/product-art.png)

Create Veo videos from text or authorized reference frames and retrieve the original task.

[简体中文](README.zh-CN.md) · [Installation and authentication](../../README.md)

Place the standalone `veo-by-acedatacloud` folder under the administrator's LibreChat `plugin/` directory, then restart the host. Connect that service in LibreChat's MCP settings with your Ace account. The package carries an HTTPS server URL and a single Skill. OAuth and access to service tools are configured by the host and user's account.

Use `veo_list_models` first. Choose `veo_text_to_video` for text or `veo_image_to_video` for reference frames you are allowed to use. Check model and resolution, confirm user authorization for one billable creation, and keep the returned task ID. Use `veo_get_task` to check that same task later.

This author candidate's artwork appears in this guide and its archive. [Existing MCP project](https://github.com/AceDataCloud/VeoMCP) · [Current pricing](https://platform.acedata.cloud/services/veo?utm_source=librechat&utm_medium=referral&utm_campaign=evergreen)
