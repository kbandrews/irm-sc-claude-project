# Platform Gotchas — Learned on Australia Demo Instances

Hard-learned behaviors from building IRM / AICT demo data through the MCP bridge and background scripts. These came from real demo instances, so **re-verify on yours** before relying on them — instance configuration (ES level, ACLs, installed plugins) changes the picture.

The universal rules (child table over parent, verify after write, business rules mutating data, choice/reference validation) are in the project instructions under "Configuration Considerations". This file adds the specifics.

---

## MCP bridge (`index.js`)

- Six tools: `test_connection`, `query_table`, `create_record`, `update_record`, `execute_action`, `run_background_script`.
- `execute_action` and `run_background_script` need a custom Scripted REST endpoint on the instance (Global scope, `/api/snc/claude_actions/execute`). Without it, only the first four tools work.
- REST basic auth on newer instances needs the `snc_basic_auth_api_access` role on the API user, even for admin. First suspect for a 401.
- "Running" in Claude Desktop's Developer settings means the process launched. It says nothing about whether tool calls work — run `test_connection`.
- One instance per MCP process (env vars `SNOW_INSTANCE`, `SNOW_USERNAME`, `SNOW_PASSWORD`). Add a second config entry for a second instance.

## Background scripts

- On ES Level 0 instances, function declarations are blocked. Write flat, sequential GlideRecord logic.
- `run_background_script` uses an `eval()`-based closure. `GlideScopedEvaluator.evaluateScript()` silently does nothing on transient objects — don't use it.
- Bulk writes: `setWorkflow(false)`, batch at about 20 records to avoid MCP HTTP timeouts, target with `addQuery('sys_id', 'IN', list)`. Hardcode sys_ids from a prior read to stay within the `sys.scripts.do` character limit.
- Background scripts are the reliable fallback when REST returns ACL blocks on GRC/TPRM tables.

## Querying

- Dot-walking reference fields in REST queries on GRC tables can return 403. Query the referenced table directly by sys_id.
- `sys_client_script` can return 400 via the REST bridge — review client scripts in the UI.
- Records can show `active=false` on one demo instance and `true` on another. If results look sparse, cross-check a second instance before concluding data is missing.

## Writes that don't behave as expected

- Business rules created through the API on `sys_script` can have the name truncated at 40 characters.
- The AICT workspace UI saves through a server-side API with `setWorkflow(false)`, so business rules don't fire on those saves regardless of configuration. Automation triggered "on save" from AICT forms needs a different trigger (scheduled job, flow, manual script).
- After every Workflow Studio publish, `latest_snapshot` on `sys_hub_flow` and `sys_hub_action_type_definition` can point to a non-existent sys_id. Fix by setting it to match `master_snapshot` via background script.

## Key tables

> ⚠️ **Conflicting guidance — verify on your instance.** `00-project-index.md` says target `sn_risk_advanced_risk` (child) for Advanced Risk records. Later demo-instance work found risks live on `sn_risk_risk` and `sn_risk_advanced_risk` was not the right target. Query `sys_db_object` for the hierarchy and inspect an existing risk's `sys_class_name` before writing.

| Purpose | Table |
|---|---|
| Risk-to-control M2M | `sn_risk_m2m_risk_control` |
| Control objectives | `sn_compliance_policy_statement` |
| Citation-to-control-objective M2M | `sn_compliance_m2m_statement_citation` |
| Control-to-entity M2M | `sn_compliance_m2m_control_entity` (fields `control`, `entity`) |
| SAE templates / sections / questions / response options | `sn_smart_asmt_template`, `sn_smart_asmt_section`, `sn_smart_asmt_question`, `sn_smart_asmt_response_option` |
| SAE automations | `sn_smart_imp_auto_rule` |
| Attestation chain | `sn_smart_asmt_instance` → `sn_smart_asmt_section_instance` → `sn_smart_asmt_question_instance` → `sn_smart_asmt_scope_item` → `sn_smart_asmt_m2m_instance_scope_item` |
| Vendors | `core_company` with `vendor=true` |
| Issues | `sn_grc_issue` |
| Images | `db_image` (not `sys_ui_image`) |
| AI systems | `alm_ai_system_digital_asset` |
| AI governance details | `sn_ai_governance_asset_governance_details` |
| AI system GRC entity | `sn_grc_ai_gov_ai_system` (links to `alm_ai_digital_asset` via `ai_system_digital_asset`) |

For AICT field-level detail, see `AICT_field_reference_VERIFIED.md`.
