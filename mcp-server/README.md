# ServiceNow MCP bridge (optional)

Lets Claude Desktop query and update one ServiceNow demo instance per connection.

Setup steps are in `project-knowledge/setup-guide-mcp-claude-desktop.md` — they're also in the Claude project, so SCs can ask Claude to walk them through it.

- Tools: `test_connection`, `query_table`, `create_record`, `update_record`, `execute_action`, `run_background_script`.
- `execute_action` and `run_background_script` need a Scripted REST endpoint (`/api/snc/claude_actions/execute`) on the instance. That endpoint isn't included — see the open items in `MAINTAINERS.md`.
- Credentials go in environment variables in `claude_desktop_config.json`. Never commit them.
