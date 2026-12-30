# IRM SC Assistant — Project Index
**Project type:** Shared IRM Solutions Consulting toolkit
**Release baseline:** Australia
**Audience:** IRM Solutions Consultants (instance-agnostic)
**Maintenance:** see `MAINTAINERS.md` in the distribution package (not uploaded to the project)

> **How Claude uses this file:** This is the authoritative map of everything in the project. When responding to any request, consult this index first to identify the right file(s) before generating from scratch. Files marked ★ are highest-priority — always load when relevant.

> **Self-contained by design:** Everything this project needs is in the project instructions and these project files. No skills or plugins need to be installed. The only optional dependencies are web search (for live docs lookups), the SSC connector (competitive intel), and the local MCP bridge (for operating on a demo instance from Claude Desktop). Personal context — instance URLs, confirmed SKUs, MCP connection names — lives in each SC's own Claude profile preferences, never in this shared project (Section 4).

---

## Quick-Reference: What Do You Need?

| I need to… | Go to… |
|---|---|
| Build or prep a demo narrative | `narrative-00-how-to-use.md` (routing) → correct `narrative-0X` |
| Run discovery / pre-call prep | `discovery-cheat-sheet.md` |
| Check SKU scope before anything | `narrative-00-how-to-use.md` → SKU table |
| Look up Australia-release config / feature | Product documentation files (names begin with `servicenow-docs-`) → `servicenow-docs-not-loaded.md` → live fetch chain (`docs-fetch-reference.md`). Configure steps, tables / roles / properties, integrations and non-AICT Now Assist are fetched live automatically. |
| Answer an RFP / RFI / vendor questionnaire | RFP workflow in project instructions → `rfp-response-workflow.md`, `common-rfp-questions.md`, `rating-edge-cases.md`, `capability-summary-template.md`, `servicenow-rfp-seed-questions.md` |
| Demo policy redlining (M365 / SharePoint / OneDrive) | `setup-guide-m365-policy-redlining.md` |
| Build tailored entity / risk / control demo data | `demo-data-build-guide.md` (outline only — see note in file) |
| Get competitive positioning | SSC connector (if connected); otherwise verified public sources only |
| Find my instance URL / SKUs / MCP connection | Your own profile preferences (Section 4) |
| Understand a platform behavior or table | `platform-gotchas.md`, `AICT_field_reference_VERIFIED.md`, Section 3 below → product docs → live fetch chain |
| Set up MCP connection to my demo instance | `setup-guide-mcp-claude-desktop.md` |
| Set up my personal profile | `user-profile-template.md` |

---

## Section 1: Project Knowledge Files (Ground Truth)

These files live directly in the Claude project. They are the **highest-priority source** — authoritative over web search and training knowledge.

### ★ Narrative & Demo Prep

| File | Purpose | When to Use | SKU Gate |
|---|---|---|---|
| `narrative-00-how-to-use.md` | Master routing guide — SKU table, intake checklist, trigger phrase → narrative mapping, combining narratives | **Always consult before generating any narrative** | — |
| `narrative-01-third-party-breach.md` | Vendor breach, CISO/CRO persona, 45–60 min | Third-party breach trigger | ⚠️ TPRM SKU required |
| `narrative-02-regulatory-exam.md` | Regulatory exam / MRA, GRC Manager persona, 45–60 min | Regulatory exam trigger | IRM Pro — safe default |
| `narrative-03-ai-governance.md` | Board AI governance pressure, CISO/CRO persona, 45–60 min | AI governance trigger | ⚠️ AI Control Tower SKU required |
| `narrative-04-health-plan-connected-platform.md` | Health plan multi-domain connected story, 35 min, anti-MetricStream | Multi-domain eval, health plan audience | ⚠️ TPRM + BCM required |
| `narrative-06-privacy-management.md` | Privacy Management framework, incumbent displacement (OneTrust, TrustArc, BigID), 45–60 min | Privacy Management in scope | ⚠️ Privacy Management SKU required |
| `discovery-cheat-sheet.md` | Universal + vertical discovery questions with narrative routing, listen-for cues, SKU confirmation prompts | Pre-call research and live discovery | — |

> **Note:** Narrative 05 (RCM) is referenced in `narrative-00` but not yet written. RCM runs on IRM Pro — no separate SKU needed.

### ★ RFP / RFI Response Reference

| File | Purpose | When to Use |
|---|---|---|
| `rfp-response-workflow.md` | Full 4-phase RFP workflow with question analysis, verification flags and vertical notes | Detail behind the summary workflow in the project instructions |
| `common-rfp-questions.md` | Pre-built defensible responses for frequently asked IRM RFP questions | First reference when rating any question |
| `rating-edge-cases.md` | Capabilities frequently over- or under-rated, with correct rating and rationale | Ambiguous questions, or before rating anything "OOTB" |
| `capability-summary-template.md` | Standard response format for capability summaries | Output format for written justifications |
| `servicenow-rfp-seed-questions.md` | Comprehensive question library across all IRM product areas | Discovery, self-assessment, practice questions |

### ★ Setup Guides

| File | Purpose | When to Use |
|---|---|---|
| `setup-guide-m365-policy-redlining.md` | M365 / SharePoint / OneDrive policy redlining in Compliance Workspace | Auto-triggered by project instructions on redlining / collaborative policy authoring |
| `setup-guide-mcp-claude-desktop.md` | MCP bridge setup (Node.js, Claude Desktop config, credentials, verification) | First-time connection of Claude Desktop to a demo instance |
| `user-profile-template.md` | Personal profile template for profile preferences | Onboarding a new SC |
| `demo-data-build-guide.md` | Outline for building tailored entity / risk / control demo data | Seeding GRC demo data — incomplete, see note in file |

### Platform Reference

| File | Purpose |
|---|---|
| `platform-gotchas.md` | MCP bridge, background script, query and write behaviors learned on demo instances; key table names |
| `AICT_field_reference_VERIFIED.md` | AI Control Tower field reference verified against `sys_dictionary` |
| `docs-fetch-reference.md` | How to query ServiceNow's LLM-readable docs on GitHub live — coverage map, automatic fetch triggers, fast path, search patterns, folder routing, token limits |

### Product Documentation (Large Reference Files)

Files whose names begin with `servicenow-docs-`. Each states its source and pull date at the top. Generated by the doc sync process in the distribution package — do not edit by hand. **These are a subset of the official docs** — the rest is fetched live.

| File | Covers | Not loaded (fetched live automatically) |
|---|---|---|
| `servicenow-docs-governance-risk-compliance.md` | IRM / GRC overviews, concepts, setup and use: Policy & Compliance, Risk, Audit, TPRM, BCM, OR, RCM, Privacy, AI Risk & Compliance | Configure sections, Classic UI / Classic workspace, Reference (tables, fields, roles, properties), integrations, "installed with" lists |
| `servicenow-docs-intelligent-experiences.md` | AI Control Tower (Super Intelligence Control Tower, including AI Gateway), GRC AI agents, landing and overview pages | All other Now Assist and AI platform topics |
| `servicenow-docs-not-loaded.md` | Title → path index of every topic in the two publications above that is not loaded, for direct live fetch | — |

> Every other publication is not loaded. The project instructions and `docs-fetch-reference.md` say when to fetch live: automatically, for anything not loaded, not clearly answered, or possibly newer than the pull date.

---

## Section 2: Known Platform Config Constraints (Universal)

These are hard-learned ServiceNow platform behaviors that apply broadly — always consider before attempting any API or background script operation:

- **Bulk ops → background scripts:** Never use sequential MCP `update_record` calls for bulk data; always use `sys.scripts.do` with `GlideRecord` and `addQuery('field', 'IN', joinedList)`
- **MCP write limitations:** ACL, security, and catalog table writes are blocked via API even for admin — use the UI for anything requiring `security_admin` elevation
- **VA LLM topic variable access:** Dynamic Choice node values are inaccessible from Script Action nodes — only LLM-enabled Text input node values populate `vaVars`
- **UCF validation:** Set `sn_comp_ucf.deactivate_deprecated_docs = false` when a demo instance has more UCF authority documents than the sandbox shared list
- **RCM table delete ACL:** `sn_grc_reg_change_regulatory_feed` delete ACL defaults to `nobody` — change to `admin` via `sys_security_acl.list` if you need to reset RCM demo data
- **SAE auto-mapping:** AI Impact Assessment only auto-maps risks and controls to AI assets when using the default assessment questionnaire
- **Cross-scope ACL / table inheritance:** Creating records on parent tables produces base-class records — always target the concrete child table for proper `sys_class_name` and field set
- **ES Level 0 instances:** Background script engine blocks all function definitions — no `function` syntax in `sys.scripts.do`. If you hit this, your instance is ES Level 0 (verify ES toggle in System Properties)

> More specifics: `platform-gotchas.md`. Instance-specific quirks belong in each SC's own profile preferences — see Section 4.

---

## Section 3: Key ServiceNow Tables (IRM — Frequently Referenced)

| Table | Purpose |
|---|---|
| `sn_risk_risk` | Risk records (base) |
| `sn_risk_advanced_risk` | Advanced Risk records — ⚠️ conflicting guidance, see `platform-gotchas.md` before writing risks |
| `sn_compliance_policy` | Policy records |
| `sn_compliance_policy_statement` | Policy statements / control objectives |
| `sn_compliance_m2m_statement_citation` | Citation-to-control-objective M2M |
| `sn_grc_reg_change_regulatory_feed` | RCM regulatory feed records |
| `alm_ai_system_digital_asset` | AI system records (AI Control Tower) |
| `cmdb_ai_system_component_product_model` | AI system component product model |
| `sn_ai_governance_asset_governance_details` | AI Control Tower governance details |
| `item_option_new` | Catalog item variables |
| `question_choice` | Catalog variable choice options |
| `sn_risk_advanced_ram` | Risk Assessment Methodology (Advanced) |
| `sn_tprm_dd_element` | Third-party element records (TPRM) |
| `sn_tprm_dd_m2m_engagement_element` | Engagement-element junction (TPRM) |
| `sn_vdr_risk_asmt_repeating_assessment` | TPRM monitoring plan / repeating assessment |
| `sn_vdr_risk_asmt_sae_questionnaire_template` | SAE questionnaire templates |
| `sn_compliance_citation` | Citations linked to authority documents |

---

---

## Section 4: Personal Profile (Each SC Maintains Their Own)

This project is shared. Each SC puts their own context in **their Claude profile preferences** (Settings → Profile), using `user-profile-template.md`:

- Demo instance URLs and the SKUs confirmed on each
- MCP server connection names
- Instance-specific configuration quirks
- Primary verticals and account focus

**Never add a personal profile as a project file.** Every SC would see it, and Claude could apply one SC's instances and SKUs to another SC's session.

When no profile is present, Claude gives instance-neutral guidance and asks for whatever it needs.

---

## Section 5: External Resources (Universal)

| Resource | Purpose |
|---|---|
| ServiceNow GitHub Docs — `github.com/ServiceNow/ServiceNowDocs` (branch: `australia`) | LLM-readable release docs; source for the product documentation files and the live fetch chain |
| SSC connector (if connected) | Competitive intel, customer stories, sales plays |

---

## Section 6: Files & Capabilities Planned (Not Yet Built)

| Item | Description | Priority |
|---|---|---|
| `narrative-05-rcm.md` | Full RCM narrative file (referenced in narrative-00 but not yet created) | Medium |
| `persona-library.md` | Deep persona profiles: CRO, CISO, CCO, Head of TPRM, AI Governance Lead, BCM Director × 3 verticals | Medium |
| `vertical-regulatory-map.md` | By-vertical regulation inventory with IRM module mapping and demo data seeds | Medium |
| `objection-handling-library.md` | Top 20 IRM objections with defensible responses, competitive framing | Medium |

---

---

## Section 7: Authoring Principles (Always Apply)

These govern every output regardless of request type:

1. **SKU gate before narrative** — Confirm scope before generating any demo content. No exceptions.
2. **Defensible over complete** — Accurate capability ratings over inflated claims in RFP/competitive contexts.
3. **Execute over explain** — Run scripts and operations directly; don't propose steps before acting.
4. **Root cause over workaround** — Understand platform behavior before accepting a fix.
5. **Child table over parent** — Always create/query on the concrete child table, not the base class.
6. **Verify after write** — A 200 response confirms transport, not data integrity. Always re-query.
7. **Background script for bulk** — Bulk ServiceNow operations always go through `sys.scripts.do`, never sequential API calls.
8. **Australia release default** — All feature availability and config guidance defaults to Australia unless stated otherwise.
9. **Instance-neutral by default** — Never assume the user's instance, SKUs, or MCP connections; use their profile preferences if present, otherwise ask.

---

---

*Update this index whenever a shared file is added or removed, a universal platform behavior is confirmed, or the release baseline changes. Personal or instance-specific context belongs in each SC's profile preferences.*
