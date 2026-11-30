# Google Search by Ace Data Cloud

![Google Search product artwork](assets/product-art.png)

Search the public web with Google and control result country and language.

[简体中文](README.zh-CN.md) · [Installation and authentication](../../README.md)

Place the standalone `google-search-by-acedatacloud` folder under the administrator's LibreChat `plugin/` directory, then restart the host. Connect that service in LibreChat's MCP settings with your Ace account. The package carries an HTTPS server URL and a single Skill. OAuth and access to service tools are configured by the host and user's account.

Use `serp_list_countries` and `serp_list_languages` to map the intended locale. Confirm that the user authorizes the billable public search, then call `serp_google_search` with that query. Keep source URLs and report the country and language. The response is synchronous.

This author candidate's artwork appears in this guide and its archive. [Existing MCP project](https://github.com/AceDataCloud/SerpMCP) · [Current pricing](https://platform.acedata.cloud/services/serp?utm_source=librechat&utm_medium=referral&utm_campaign=evergreen)
