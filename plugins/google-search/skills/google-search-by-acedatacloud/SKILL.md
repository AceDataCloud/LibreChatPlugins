---
name: google-search-by-acedatacloud
description: Search the public web with Google and control result country and language.
---

# Google Search in LibreChat

Use `serp_list_countries` and `serp_list_languages` to map the intended locale. Confirm that the user authorizes the billable public search, then call `serp_google_search` with that query. Keep source URLs and report the country and language. The response is synchronous.

Connect the service in LibreChat using your own Ace account. Keep each action within the service access and budget the user authorizes. [Current service pricing](https://platform.acedata.cloud/services/serp?utm_source=librechat&utm_medium=referral&utm_campaign=evergreen)
