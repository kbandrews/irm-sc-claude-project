# User Profile Template — for IRM SC Project

This template captures the personal/instance-specific context Claude needs to give you personalized guidance in the IRM SC project. Filling it in once means Claude won't have to ask about your instance, your SKUs, or your MCP setup every session.

---

## How to use this template — pick the option that fits your access

### ✅ Option 1 (Recommended for everyone): Custom Instructions

This works regardless of project sharing permissions, persists across all interfaces (Claude Desktop, claude.ai web, mobile), and works in Incognito mode.

1. In Claude (Desktop or web), go to **Settings → Profile**
2. Find the **Custom Instructions** field (sometimes labeled "What should Claude know about you?")
3. Copy the content below the line marker, fill in your details, and paste it into that field
4. Save

Custom Instructions are loaded into every conversation automatically. Claude will have your profile in context for every session without you needing to do anything else.

> **Don't add your profile as a project file.** The project is shared — a profile file in project knowledge would be visible to every SC, and Claude could apply your instances and SKUs to someone else's session.

### ✅ Option 2 (Fallback): Session-start intake

If you can't or don't want to do either of the above, just paste your filled-in profile at the start of any session where you want personalized guidance, and ask Claude to "remember this for the session." This works but you'll have to repeat it each session.

---

# ─── BEGIN TEMPLATE (copy from here) ─────────────────────────

## My IRM SC Profile

**Name:** [Your name]  
**Role:** ServiceNow IRM Solutions Consultant  
**Primary verticals:** [e.g., Insurance / Health Plan, Healthcare Provider, Life Sciences / Pharma]  
**Region / patch:** [e.g., AMS East, EMEA, APAC]

### Active demo instances

When I reference "my instance" or ask for demo content, default to these:

| Instance | URL | Release | Confirmed SKUs | Primary Use |
|---|---|---|---|---|
| **[my-primary-instance]** | `[my-instance].service-now.com` | Australia | [confirmed SKUs — see SKU shorthand below] | Primary dev / demo |
| **[poc-instance-if-any]** | `[instance].service-now.com` | [release] | [SKUs] | [purpose] |

**SKU shorthand to use above:**

- `IRM Pro` — includes Policy & Compliance, Risk (Classic + Advanced), Audit, SAE, RCM
- `IRM Enterprise` — IRM Pro + Risk Events / Operational Loss
- `TPRM` — separate SKU
- `AI Control Tower` — separate SKU (a.k.a. ACT)
- `BCM` — separate SKU (also enables Operational Resilience)
- `Privacy Management` — separate SKU
- `Now Assist for IRM` — add-on
- `Integration Hub` — required for M365 redlining and many spokes; specify tier (Pro / Enterprise / Automation Engine)
- `UCF Connector` — for authority document content

### MCP server connections (if applicable)

> **Don't have MCP set up yet?** → See `setup-guide-mcp-claude-desktop.md` first. That walks you through installing the Node.js bridge, editing `claude_desktop_config.json`, and verifying the connection. Come back here to fill in the names and paths once it's working.

If I use the ServiceNow MCP server to let Claude operate on my instances, route MCP calls based on this map:

| MCP connection name | Instance |
|---|---|
| `servicenow-[my-shortname]` | [my-primary-instance] |
| `servicenow-[other-shortname]` | [other-instance] |

- MCP script location: `[/path/to/my/servicenow-claude-mcp/index.js]`
- Full Claude Desktop restart required after editing `claude_desktop_config.json`

### Instance-specific quirks

Universal platform constraints are in `00-project-index.md` Section 2. These are things specific to *my* instance(s):

- **`[instance-name]`:** [e.g., ES Level 0 — background scripts can't use `function` declarations]
- **`[instance-name]`:** [e.g., custom ACL on `sn_compliance_policy` requires elevated role]
- **`[instance-name]`:** [any in-progress build that isn't demo-ready yet]

### Personal external resources

| Resource | URL | Purpose |
|---|---|---|
| [e.g., custom RSS feed] | [URL] | [e.g., RCM demo regulatory feed] |

### Other context for Claude

- [e.g., "I default to Workspace UI in demos, not Classic"]
- [e.g., "My demos typically run 35 minutes — keep narratives tight"]
- [e.g., "I cover named accounts X, Y, Z — surface their context when those names come up"]

# ─── END TEMPLATE ───────────────────────────────────────────

---

## Notes

- **Update whenever your instance state, SKU mix, or demo focus changes.** Stale profile info is worse than no profile.
- **If you maintain both Custom Instructions and a project file**, keep them in sync. Custom Instructions wins if they differ (it's loaded earlier in context).
- **Other SCs' profiles in the project (if any) are not yours.** Claude is instructed to treat them as belonging to that specific SC only.
