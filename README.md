# IRM SC Assistant

A shared Claude project for ServiceNow IRM Solutions Consultants: demo narratives, discovery, RFP/RFI responses, and platform configuration reference for the current release family (Australia).

It is self-contained — no skills or plugins to install.

## If you're an SC using the project

1. **Join the shared project** (ask the maintainer for access).
2. **Turn on web search** in your Claude settings. The project holds only part of ServiceNow's docs. Claude uses web search to read the rest live — configuration steps, table and role names, integrations, most Now Assist topics — and to check anything that may be out of date. Without it, Claude can't look those up.
3. **Add your profile.** Open `user-profile-template.md` in the project, fill it in, and paste it into your Claude profile preferences (Settings → Profile). Don't upload it to the project — the project is shared.
4. *(Optional)* To let Claude Desktop query and update your demo instance, follow `setup-guide-mcp-claude-desktop.md`. The code is in `mcp-server/`.

Start any demo request by telling Claude which SKUs are in scope. It will ask if you don't.

## If you're the maintainer

Read `MAINTAINERS.md`. It covers first-time setup, the doc refresh process, release rollover, and the open items that still need an owner.

## Layout

```
project-instructions/   paste into the Claude project's instructions
project-knowledge/      upload every file to the Claude project
doc-sync/               rebuilds the product doc files from ServiceNow's GitHub docs
.github/workflows/      weekly doc-sync automation
mcp-server/             optional Claude Desktop bridge to a demo instance
```
