# MCP Setup Guide — Claude Desktop → ServiceNow

## For ServiceNow IRM SCs
**Last Validated:** May 2026 | **Primary OS:** macOS (Windows in Appendix A)

---

## What this gets you

After completing this guide, you can ask Claude things like:

- *"On my instance, query `sn_risk_advanced_risk` for any risks scored above 15."*
- *"Create a Policy Statement on my instance with these fields…"*
- *"Update the state of incident INC0012345 to Resolved."*

Claude talks directly to your ServiceNow instance via a small Node.js bridge running on your laptop. Nothing is hosted in the cloud — your credentials stay local.

---

## Should you set up MCP at all?

**You probably don't need it if** you're only using the project for:
- Reading project files (narratives, RFP references, setup guides)
- Drafting demo narratives or RFP responses
- Asking platform/configuration questions

**You do need it if** you want Claude to:
- Read live records from your demo instance
- Create or update records on your instance
- Run background scripts or trigger flows

> If you're not sure, skip MCP for now. You can always set it up later. The project works fully without it.

---

## Time required

- **First-time setup:** ~20-30 minutes
- **Adding a second instance later:** ~3 minutes

---

## Prerequisites checklist

Confirm each of these before starting. If any are missing, stop and resolve them first.

- [ ] **macOS or Windows 10/11** (this guide assumes macOS; Windows differences are in Appendix A)
- [ ] **Claude Desktop installed** — download from `claude.ai/download` if you don't have it
- [ ] **Node.js 18 or later** installed — check by opening Terminal and running `node --version`. If you see something like `v18.x.x` or higher, you're good. If not, install from `nodejs.org` (LTS version)
- [ ] **A ServiceNow demo or dev instance** — your own PDI from `developer.servicenow.com`, or an SC demo instance assigned to you
- [ ] **An admin account on that instance** — username + password (SSO accounts will not work for this; see Troubleshooting #5)
- [ ] **Basic Terminal comfort** — you'll run about 4 commands total

> **Verification before continuing:** Open Terminal and run `node --version` and `npm --version`. Both should return a version number. If either fails, install Node.js first.

---

## Phase 1 — Get the MCP script onto your laptop

You have two options. Pick one.

### Option A — Download the prebuilt files (recommended)

1. **Download these two files** (provided alongside this guide):
   - `index.js` — the MCP server code
   - `package.json` — the dependency list

2. **Create a folder for them.** In Terminal:
   ```bash
   mkdir -p ~/servicenow-claude-mcp
   ```

3. **Move both files into that folder.** Use Finder or:
   ```bash
   mv ~/Downloads/index.js ~/servicenow-claude-mcp/
   mv ~/Downloads/package.json ~/servicenow-claude-mcp/
   ```

4. **Verify both files are there:**
   ```bash
   ls ~/servicenow-claude-mcp/
   ```
   You should see `index.js` and `package.json`.

### Option B — Copy the script inline

If you'd rather paste the code yourself, the full source is in Appendix B at the bottom of this guide. Create the folder, then create both files manually with your editor of choice.

---

## Phase 2 — Install dependencies

1. **Navigate into the folder:**
   ```bash
   cd ~/servicenow-claude-mcp
   ```

2. **Install the Node packages:**
   ```bash
   npm install
   ```
   *This downloads two libraries: the MCP SDK and axios (HTTP client). Takes ~30 seconds. You'll see a `node_modules/` folder appear when it's done.*

3. **Confirm the script runs without crashing:**
   ```bash
   node index.js
   ```
   You should see: `ServiceNow MCP Server running on stdio`
   
   Press `Ctrl+C` to stop it. *(It will appear to hang — that's correct. MCP servers wait for input from Claude. We're just confirming it didn't error out.)*

> **Verification checkpoint:** If `node index.js` printed the "running on stdio" line, your script is good. If it crashed with an error, see Troubleshooting #1.

---

## Phase 3 — Get your ServiceNow credentials ready

You need three things from your ServiceNow instance. Have them in a notepad before moving on.

1. **Instance hostname** — the part before `.service-now.com`
   - Example: if your instance URL is `https://yourinstance.service-now.com`, the hostname is `yourinstance.service-now.com` (full hostname, no `https://`)
   
2. **Admin username** — the local account you log in with
   - Must be a local ServiceNow account, **not** an SSO/SAML account

3. **Admin password** — the password for that account

> **Recommended ServiceNow role:** `admin`. If you can't have full admin, you need at minimum: `rest_service`, plus read/write on every table you intend Claude to touch. For IRM demos that usually means `sn_grc.admin`, `sn_risk.admin`, `sn_compliance.admin`, `sn_audit.admin`, and `sn_tprm.admin` if TPRM is in scope.

---

## Phase 4 — Edit Claude Desktop's config file

This is the single most error-prone step. Follow it exactly.

### Step 4.1 — Open (or create) the config file

1. **In Terminal, run:**
   ```bash
   open -a "TextEdit" ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

2. **If the file doesn't exist yet**, TextEdit will complain. Create it first:
   ```bash
   mkdir -p ~/Library/Application\ Support/Claude
   touch ~/Library/Application\ Support/Claude/claude_desktop_config.json
   open -a "TextEdit" ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

> **Why this path?** Claude Desktop reads MCP server definitions from this exact location on startup. It's not surfaced anywhere in the Claude UI.

### Step 4.2 — Paste the config block

Replace the entire contents of the file with this, **substituting your three values**:

```json
{
  "mcpServers": {
    "servicenow-mydemo": {
      "command": "node",
      "args": ["/Users/YOURUSERNAME/servicenow-claude-mcp/index.js"],
      "env": {
        "SNOW_INSTANCE": "yourinstance.service-now.com",
        "SNOW_USERNAME": "your.admin.username",
        "SNOW_PASSWORD": "yourpassword"
      }
    }
  }
}
```

**Three replacements to make:**

| Placeholder | Replace with |
|---|---|
| `YOURUSERNAME` (in the `args` path) | Your Mac username — run `whoami` in Terminal if unsure |
| `yourinstance.service-now.com` | Full hostname of your demo instance (no `https://`) |
| `your.admin.username` / `yourpassword` | Your ServiceNow admin credentials |

The `"servicenow-mydemo"` name is yours to choose — it's how you'll refer to this connection in conversations with Claude. Common conventions: `servicenow-yourname`, `servicenow-pdi`, `servicenow-demo`.

### Step 4.3 — Save and close

Save the file (`Cmd+S`) and close TextEdit.

> **Verification checkpoint:** Run `cat ~/Library/Application\ Support/Claude/claude_desktop_config.json` in Terminal. You should see your config printed back. If you see nothing or an error, save didn't work — try again.

---

## Phase 5 — Restart Claude Desktop (the right way)

**This is the step everyone gets wrong.** Closing the Claude window does NOT restart it. You must fully quit the app.

1. **Bring Claude Desktop to the front** (click its icon in the Dock if running)
2. **Press `Cmd+Q`** to fully quit
   - Verify it's gone: check that the dot under the Claude icon in the Dock is no longer there
3. **Reopen Claude Desktop** from Applications or Spotlight

> **Why this matters:** MCP server definitions are loaded once at app launch. Edits to `claude_desktop_config.json` are only picked up on a fresh start — not on window close/reopen.

---

## Phase 6 — Verify the connection

1. **Open a new conversation** in Claude Desktop
2. **Look for the MCP indicator** — at the bottom of the message input area, you should see a small icon or text indicating tools are available. Click it to confirm `servicenow-mydemo` is listed.
3. **Test with this prompt:**

   ```
   Use the ServiceNow MCP to test the connection to my instance.
   ```

4. **Expected response:** Claude will call `test_connection`, and you should get back something like:
   ```json
   {
     "success": true,
     "message": "Successfully connected to ServiceNow!",
     "instance": "yourinstance.service-now.com",
     "user_count": 1
   }
   ```

> **If you see `success: true`**, you're done. Skip to "What you can do now."

> **If you see `success: false` or an error**, jump to Troubleshooting.

---

## What you can do now

Four of the six MCP tools work immediately on any ServiceNow instance with admin access:

| Tool | What it does | Example prompt |
|---|---|---|
| `test_connection` | Verifies credentials | "Test my ServiceNow connection" |
| `query_table` | Reads any table | "Query my instance for the 5 most recent risks" |
| `create_record` | Inserts records | "Create a Policy on my instance titled 'Test Policy'" |
| `update_record` | Modifies records | "Update incident INC0012345 — set state to Resolved" |

Two additional tools require a custom Scripted REST endpoint that you'd build on your instance:

| Tool | Requires | What it adds |
|---|---|---|
| `execute_action` | Custom Scripted REST at `/api/snc/claude_actions/execute` | UI button clicks, state transitions, approvals, flow triggers |
| `run_background_script` | Same Scripted REST endpoint | Server-side `gs.print()` script execution with structured returns |

> The optional Scripted REST setup isn't in this guide yet. Ask in the SC channel if you want it — it's a separate ~30 minute build on the instance side.

---

## Troubleshooting

### #1 — `node index.js` crashes with `Cannot find module`

You skipped `npm install`, or you ran it in the wrong folder.

```bash
cd ~/servicenow-claude-mcp
npm install
```

Then try `node index.js` again.

### #2 — Claude Desktop doesn't show your MCP server

Almost always one of these:

| Cause | Fix |
|---|---|
| Didn't fully quit Claude Desktop | `Cmd+Q` (not close window), then reopen |
| JSON is malformed | Paste your config into `jsonlint.com` to find the syntax error — usually a missing comma or extra quote |
| Wrong path in `args` | Run `ls /Users/YOURUSERNAME/servicenow-claude-mcp/index.js` — if it returns "No such file", fix the path |
| Config file in wrong location | Must be `~/Library/Application Support/Claude/claude_desktop_config.json` exactly |

### #3 — Connection test returns `success: false` with `401 Unauthorized`

**Check this first:** on newer instances, REST basic auth requires the `snc_basic_auth_api_access` role on the user in `SNOW_USERNAME` — even for admin. Missing role is the most common cause of a 401 when the UI login works.

Otherwise, your `SNOW_USERNAME` or `SNOW_PASSWORD` is wrong, **OR** your account requires MFA/SSO.

- Verify by logging into the instance UI with the exact same credentials
- If your normal account is SSO, request a local ServiceNow account from your instance admin

### #4 — Connection returns `403 Forbidden` on `query_table`

Authentication worked but you don't have read access to that table. Either:
- Use a different table you do have access to (e.g., `incident`)
- Get additional roles assigned to your account (see Phase 3 → "Recommended ServiceNow role")

### #5 — Instance is behind corporate SSO and won't accept basic auth

ServiceNow instances configured for SSO-only access reject the REST API basic auth that this MCP uses. Options:

- **Best:** Use a local-account-enabled PDI or demo instance instead
- **Workaround:** Ask the instance admin to enable an OAuth or basic auth exception for your account
- **Don't:** Hardcode an SSO token in the env vars — it will expire

### #6 — Edited the config but Claude still sees the old version

You closed the window but didn't quit the app. The Claude process is still running in the background.

```bash
# Verify Claude is fully quit
pgrep -x "Claude" 
```

If that returns a PID, the app is still running. `Cmd+Q` from the menu bar, or:

```bash
killall Claude
```

Then reopen Claude Desktop.

---

## Adding a second instance later

Once your first connection works, adding more is just editing the config.

1. Reopen the config file:
   ```bash
   open -a "TextEdit" ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

2. Add a second block inside `mcpServers`:
   ```json
   {
     "mcpServers": {
       "servicenow-mydemo": {
         "command": "node",
         "args": ["/Users/YOURUSERNAME/servicenow-claude-mcp/index.js"],
         "env": {
           "SNOW_INSTANCE": "demo1.service-now.com",
           "SNOW_USERNAME": "admin1",
           "SNOW_PASSWORD": "pass1"
         }
       },
       "servicenow-mypoc": {
         "command": "node",
         "args": ["/Users/YOURUSERNAME/servicenow-claude-mcp/index.js"],
         "env": {
           "SNOW_INSTANCE": "demo2.service-now.com",
           "SNOW_USERNAME": "admin2",
           "SNOW_PASSWORD": "pass2"
         }
       }
     }
   }
   ```

3. **Save → `Cmd+Q` Claude → reopen.** Both connections will show up.

> The same `index.js` is reused — each connection just runs it with different env vars. No need to duplicate the script folder.

4. **Update your `user-profile-[yourname].md`** with the new connection name so Claude knows which one to route to when you say "my POC instance."

---

## Updating your user profile

Once MCP is working, fill in the `MCP server connections` section of your `user-profile-[yourname].md` (or your Custom Instructions):

```markdown
### MCP server connections

| MCP connection name | Instance |
|---|---|
| `servicenow-mydemo` | demo1 (Australia, IRM Pro + TPRM) |

- MCP script location: `/Users/yourname/servicenow-claude-mcp/index.js`
- Full Claude Desktop restart (Cmd+Q) required after editing config
```

This is what lets Claude route operations correctly when you say "on my instance" in conversation.

---

## Appendix A — Windows differences

The setup is identical in concept. Three things change:

### A.1 — Path to the config file

```
%APPDATA%\Claude\claude_desktop_config.json
```

Open it with Notepad:
```cmd
notepad %APPDATA%\Claude\claude_desktop_config.json
```

### A.2 — Path format in `args`

Use forward slashes OR escaped backslashes — pick one:

```json
"args": ["C:/Users/YOURUSERNAME/servicenow-claude-mcp/index.js"]
```

OR

```json
"args": ["C:\\Users\\YOURUSERNAME\\servicenow-claude-mcp\\index.js"]
```

Single backslashes will break the JSON.

### A.3 — Fully quitting Claude Desktop

`Cmd+Q` is macOS. On Windows:

1. Right-click the Claude icon in the system tray → **Quit**
2. Or open Task Manager → find `Claude.exe` → **End task**
3. Closing the window with the X is **not** enough — Claude keeps running in the tray

Then relaunch Claude from Start Menu.

---

## Appendix B — Full `index.js` source

If you'd rather paste the code than download the file, this is the complete script. Save it as `~/servicenow-claude-mcp/index.js`.

<details>
<summary>Click to expand</summary>

```javascript
#!/usr/bin/env node

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import axios from 'axios';

const SNOW_INSTANCE = process.env.SNOW_INSTANCE;
const SNOW_USERNAME = process.env.SNOW_USERNAME;
const SNOW_PASSWORD = process.env.SNOW_PASSWORD;
const SNOW_BASE_URL = `https://${SNOW_INSTANCE}/api/now`;

const snowAPI = axios.create({
  baseURL: SNOW_BASE_URL,
  auth: { username: SNOW_USERNAME, password: SNOW_PASSWORD },
  headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }
});

const server = new Server(
  { name: 'servicenow-config-assistant', version: '1.0.0' },
  { capabilities: { tools: {} } }
);

// ... full source is in the downloadable index.js file
// (see Phase 1, Option A)
```

</details>

The complete source is in the `index.js` file provided alongside this guide. Use that as the source of truth.

---

## Appendix C — `package.json`

If you're creating files manually instead of downloading, this is what `package.json` needs to contain:

```json
{
  "name": "servicenow-claude-mcp",
  "version": "1.0.0",
  "type": "module",
  "main": "index.js",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "axios": "^1.7.0"
  }
}
```

The `"type": "module"` line is required — the script uses ES module imports.

---

## When something breaks later

MCP connections occasionally stop working after macOS updates, Node.js upgrades, or password rotations. The diagnosis order is:

1. **Did Claude Desktop see the config?** Check the tools indicator in the bottom of the input area.
2. **Does `node index.js` still run?** If not, dependencies broke — `npm install` again.
3. **Did your password rotate?** Update `SNOW_PASSWORD` in the config, full restart Claude.
4. **Did Node.js update past a major version?** Reinstall dependencies — `rm -rf node_modules && npm install`.

If you get stuck, paste the error into a Claude conversation and ask for help — Claude has full context on this setup.
