# AICT Field Reference — Instance-Verified

**Source:** `sys_dictionary` on a fully-installed AICT instance (Australia).
**Verified:** 2026-08-05.

**Scope caveat:** these are fields defined **at each level only**. Inherited
fields are not listed — `alm_ai_*` tables inherit from `alm_information_asset`
and `alm_asset`; task-derived tables inherit from `task`;
`sn_grc_ai_gov_ai_system` inherits GRC base fields. Per platform behavior,
field definitions live on the parent while records live on the child, so the
REST API accepts inherited fields on the child even though they do not appear
in the child's own dictionary entries.

---

## 1. `sn_ai_governance_asset_governance_details` — the governance hub

Every AICT governance concept hangs off this table.

| Field | Label | Type | Notes |
|---|---|---|---|
| `asset` | Asset | reference → `alm_ai_digital_asset` | **mandatory** |
| `governed` | **Management status** | boolean | **This is the Managed / Unmanaged flag** |
| `risk_score` | Risk score | integer | **mandatory** |
| `inherent_risk_rating` | Inherent Risk Rating | string | |
| `risk_rollup_result` | Risk rollup result | reference → `sn_grc_ai_gov_risk_assessment_result` | |
| `lifecycle_phase` | Lifecycle phase | reference → `sn_ai_governance_lifecycle` | |
| `asset_status` | Asset status | string | |
| `asset_state` | Asset state | string | |
| `evaluation_status` | Evaluation status | integer | |
| `duplicate_status` | Duplicate status | string | |
| `duplicate_of` | Duplicate of | reference → self | dedupe chain |
| `publishable` | Publishable | integer | likely gates Agent 365 publish |
| `deployed_at` | Deployed | date/time | |
| `status` | Status | integer | |

**Naming trap:** the docs and UI say "Managed vs Unmanaged assets." The field is
`governed`, labeled "Management status." Anyone scripting or building a report
against "managed" finds nothing.

---

## 2. `alm_ai_digital_asset` — parent asset class

| Field | Label | Type | Notes |
|---|---|---|---|
| `external_ref_id` | External record reference | string | **external AI identity anchor** |
| `source_system` | Source system | string | **which system it came from** |
| `servicenow_ref_id` | Servicenow record reference | document_id | polymorphic |
| `servicenow_ref_table` | Servicenow table | table_name | pairs with above |
| `license_details` | License details | reference → `alm_license` | |
| `supported_locations` | Supported locations | glide_list → `cmn_location` | data residency |

`external_ref_id` + `source_system` is how a discovered third-party asset keys
back to its origin. That pair is what makes reconciliation across AWS, Azure,
GCP, and Moveworks possible without duplicates.

`servicenow_ref_id` + `servicenow_ref_table` is the polymorphic link to the
native record for ServiceNow-built AI.

`supported_locations` is a straightforward answer to EU data-residency questions.

---

## 3. `alm_ai_system_digital_asset` — composition

| Field | Label | Type |
|---|---|---|
| `ai_models` | AI models | glide_list → `alm_ai_model_digital_asset` |
| `ai_prompts` | AI prompts | glide_list → `alm_ai_prompt_digital_asset` |
| `evaluation_datasets` | Evaluation datasets | glide_list → `alm_ai_dataset_digital_asset` |
| `evaluation_metrics_report` | Evaluation metrics report | string |

An AI System composes many models, prompts, and evaluation datasets via
multi-reference lists. Useful demo beat: one system, its models, and the
datasets it was evaluated against, all on one form.

---

## 4. `sn_grc_ai_gov_ai_system` — the GRC risk object

This is a full GRC risk record, not a lightweight pointer.

**Bridge to inventory**

| Field | Label | Type | Notes |
|---|---|---|---|
| `ai_system_digital_asset` | AI digital asset | reference → `alm_ai_digital_asset` | **mandatory — this is the AICT ↔ GRC bridge** |

**Ownership**

| Field | Type |
|---|---|
| `analyst` | reference → `sys_user` (**mandatory**) |
| `analyst_group` | reference → `sys_user_group` |
| `business_owner` | reference → `sys_user` |
| `business_unit` | reference → `business_unit` |
| `department` | reference → `cmn_department` |

**Quantitative risk — currency fields**

| Field | Label |
|---|---|
| `inherent_ale` | Inherent ALE |
| `residual_ale` | Residual ALE |
| `target_ale` | Target ALE |

**ALE = Annualized Loss Expectancy.** AI risk can be expressed in money, not
just a heat-map colour. This is the CFO and CRO conversation, and it is
quantitative-risk territory — meaning Advanced Risk.

**Qualitative risk**

`inherent_rating`, `residual_rating`, `target_rating`,
`qualitative_inherent_rating`, `qualitative_residual_rating`,
`qualitative_target_rating`, `control_effectiveness_rating`,
`risk_classification` (reference → `sn_grc_choice`),
`compliance_score` (integer, percent),
`risk_rollup_result` (reference → `sn_grc_ai_gov_risk_assessment_result`)

**Workflow and access**

| Field | Type | Notes |
|---|---|---|
| `state` | string | |
| `state_model` | reference → `sn_grc_workspace_state_model` | GRC Workspace state machine |
| `eba_restriction` | boolean | **Entity Based Access restriction** |
| `parent` | reference → self | hierarchical AI systems |
| `number`, `name`, `description` | | `name` mandatory |
| `work_notes`, `comments`, `comments_and_work_notes` | journal | |

### The SKU gate — now three independent proofs

1. `sn_grc_ai_gov_risk_assessment_result` **extends**
   `sn_risk_advanced_risk_assessment_result`
2. `risk_assessment_methodology` **references**
   `sn_risk_advanced_risk_assessment_methodology`
3. `eba_restriction` implements **GRC: Entity Based Access**

Plus ALE-based quantitative risk, which is an Advanced Risk capability.

AI risk and compliance is not a light GRC veneer over AICT — it is Advanced
Risk Management applied to AI systems. **Core AICT inventory does not require
IRM. The Govern pillar does.** Say this plainly in scoping conversations.

---

## 5. `sn_ai_governance_asset_use_purpose` — the risk-classification intake

| Field | Label | Type |
|---|---|---|
| `ai_asset` | AI asset | reference → `sn_ai_governance_asset_governance_details` |
| `intended_outcome` | Intended outcome of the AI system | integer |
| `autonomy_level` | System autonomy level | integer |
| `human_involvement_level` | Level of human involvement | integer |
| `interaction_type` | Interaction type with end users | integer |
| `people_affected` | People affected by the AI system | glide_list |
| `data_used` | Data used by the system | glide_list |
| `output_type` | Type of output produced | glide_list |
| `usage_area` | Area where the AI system is used | glide_list |
| `additional_details` | Additional use and purpose details | string |

**This is the highest-value demo artifact in the schema.** These fields map
almost one-to-one onto EU AI Act risk-classification criteria: intended
purpose, autonomy, human oversight, affected persons, data categories, output
type, and deployment domain.

The beat: *"The regulation requires you to classify each system by intended
purpose, autonomy, human oversight, and who it affects. Here is the intake form
that asks exactly those questions — and the answers drive the risk tier
automatically."* Far stronger than a generic inventory claim, and hard for a
standalone tool to match without the workflow underneath.

Note it hangs off **governance details**, not the digital asset directly.

---

## 6. `sn_ai_governance_automation_rule`

| Field | Label | Type | Notes |
|---|---|---|---|
| `name` | Name | translated_text | mandatory |
| `table` | Table | table_name | mandatory |
| `query_condition` | Query condition | string | mandatory — encoded query |
| `type` | Type | choice | mandatory |
| `active` | Status | boolean | |
| `description` | Description | translated_text | |

Shape: *for table X, when encoded query Y matches, apply action type Z.*
This is the mechanism behind automatic promotion of discovered assets to
Managed. Pull `sys_choice` for `type` to enumerate the available actions.

---

## 7. `sn_ai_governance_lifecycle`

| Field | Label | Type |
|---|---|---|
| `name` | Lifecycle phase | translated_text |
| `parent` | Parent | reference → self |

Lifecycle phases are hierarchical — parent phases with child sub-phases,
rather than a flat state list.

---

## 8. Record-flow summary

```
alm_ai_digital_asset  (+ typed child: system / model / prompt / dataset / mcp)
   │  external_ref_id + source_system  → origin of discovered external AI
   │  servicenow_ref_id + _ref_table   → native ServiceNow AI record
   │
   ├─ sn_ai_governance_asset_governance_details   (asset →, mandatory)
   │     governed  → Managed / Unmanaged
   │     risk_score, inherent_risk_rating, lifecycle_phase
   │     duplicate_of → dedupe chain
   │     │
   │     └─ sn_ai_governance_asset_use_purpose    (ai_asset →)
   │           EU AI Act classification inputs
   │
   └─ sn_grc_ai_gov_ai_system   (ai_system_digital_asset →, mandatory)
         ALE + qualitative ratings + compliance score
         risk_assessment_methodology → Advanced Risk
         risk_rollup_result → extends Advanced Risk rollup
         state_model → GRC Workspace
```

---

## 9. Remaining pulls

- `sys_choice` for: `governance_details.status` / `evaluation_status` /
  `asset_status` / `asset_state`, `automation_rule.type`, all
  `use_purpose` integer fields, `ai_system.state`
- `sn_ai_governance_lifecycle` record values — the actual phase names
- `sn_grc_ai_gov_compliance_evaluation` and `_configuration` fields
- Trace collector config fields (`sn_aict_trace_coll_collector_config_*`)
- Inherited fields from `alm_information_asset` — where `name`, `owner`, and
  base state most likely live
