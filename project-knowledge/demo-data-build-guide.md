> ⚠️ **Incomplete in this project.** This guide refers to five companion files under `references/` (intake-questions, phase-runbook, human-steps, platform-traps, field-map) that are not included. Treat the phase table as an outline only until those files are added — see MAINTAINERS.md, open items.

> Reference guide for building tailored IRM demo data in a sandbox instance (entities, risks, controls). Use when an SC wants to seed, build, script or repeat GRC / Policy and Compliance demo data.

# Demo Data-Entity-Risks-Controls Build

Turns a customer story into a working entity, risk and control data set in a ServiceNow IRM sandbox, tailored to the customer's industry, regulation and process area. Claude drafts and writes the data. The human approves, generates and publishes in the UI.

## What gets built

1. Source records: business processes, business applications, personas, company (only the types the user chooses)
2. Libraries: risk framework, risk statements in three levels, control objectives, and their links to citations. Existing authority documents and their citations are always used first. Claude queries the instance for them first. New citations are created only together with a new authority document, and a new document only if none fits
3. An entity type and entity filter, plus the links from risk statements and control objectives to the entity type, and the mapping of each control objective to the risk statement it mitigates (`sn_risk_m2m_risk_definition_policy_statement`). The mapping must exist before generation, because generation uses it to link each entity's risks to its controls
4. After the human generates entities: verification of the generated entities, risks, controls and risk to control links, then completion of the generated records, which come out sparse (entity description, appetite and tolerance; control description, supplemental guidance, type, enforcement, key control, frequency, attestation frequency; checks on the risks)
5. A hand-off for attestations, which a human performs

Out of scope: anything audit related (test templates, test plans, audit plans, engagements, projects, issues, compliance cases). If asked, say it is outside this skill.

## Ground rules

These exist because the platform often returns success while ignoring a write, and because library wording locks at generation.

- **Sandbox only.** Confirm in intake that the target is a sandbox or demo instance and which release it runs. Production or customer instance: stop.
- **Ask before any write.** A write is any insert, update, delete, UI action, script or execute call. Before the first write of each phase, state the instance, the tables and the record counts, and wait for a yes. A yes covers that phase only. Reads for preflight and verification need no asking once the target is confirmed.
- **Intake before building.** Draft and write nothing until intake is answered. Ask in at most two rounds.
- **No hardcoded sys_ids.** Look up classes, choices, templates, methodologies, categories and users by name at run time and say what matched. Zero or several matches: stop and ask.
- **Check the dictionary first.** Confirm every field against the instance dictionary, including parent tables, before writing.
- **Preview, then approve.** Show the draft library and the volume arithmetic before any write.
- **Verify every write** by re-reading the record and diffing it against what was sent. A 200 response proves transport only.
- **Human steps are stated plainly.** Stop, use the callout format in `references/human-steps.md`, and end the turn.
- **Mark what you could not confirm** as unverified. Never guess table names, UI labels or roles.
- **Inspect before creating.** Query one existing record of each type first and create on the concrete child table.
- **Map objectives to risk statements before the human generates.** Every control objective needs a row linking it to the leaf risk statement it mitigates. Without it, generated risks and controls are not linked to each other and every entity has to be repaired afterwards. Verify the rows at the stop point and the resulting risk to control links in Phase 4. Never call a build ready to generate until this is done.
- **Complete the generated records.** Generation creates an entity, risks and controls with most descriptive fields empty or generic. Phase 4 is not finished until the entity, every control and every risk has been compared with a complete working record from an earlier demo and populated to match, and the fields deliberately left empty are listed with the reason. A build that stops at counts and the three control patch fields is incomplete.
- **Short reports:** what changed, what failed, what is needed.

No ServiceNow connector available: produce the intake summary, the preview package and the human-step list, state that nothing was written, and never simulate query results.

## Workflow

| # | Step | Who | Read |
|---|---|---|---|
| 1 | Intake round A: instance, SKUs, customer, regulation, process, source records, counts | User answers | `references/intake-questions.md` |
| 2 | Preflight, reads only: release, plugins, dictionary, choices, templates, existing data, business rules | Claude | `references/phase-runbook.md` (Preflight) |
| 3 | Intake round B: authority document decision (existing candidates found in preflight), then entity class and methodology decision, then volumes. Wait for each answer | User decides | `references/intake-questions.md` |
| 4 | Draft and preview: library, volume arithmetic, write list, human steps. Get approval (H1) | User approves | `references/phase-runbook.md` (Preview) |
| 5 | Phase 1 source records, Phase 2 libraries, Phase 3 entity type, filter and links. Ask before each | Claude | `references/phase-runbook.md` |
| 6 | Stop point: restate the volume arithmetic and confirm the objective to risk statement mapping rows exist | Claude | |
| 7 | Generate entities in the UI (H4), plus H3 first if the objective workflow is on | Human | `references/human-steps.md` |
| 8 | Phase 4: verify generated counts and risk to control links, complete the entity, risk and control fields, verify |  Claude | `references/phase-runbook.md` (Phase 4) |
| 9 | Move generated controls out of Draft (H5) | Human | `references/human-steps.md` |
| 10 | Attestations (H7), after the prerequisites listed there | Human | `references/human-steps.md` |
| 11 | Final report | Claude | below |

## Reference files

- `references/intake-questions.md`: the questions, defaults, the entity class decision, and the intake summary to confirm
- `references/phase-runbook.md`: preflight, preview template, write protocol, Phases 1 to 4, final report
- `references/human-steps.md`: every step a person performs, when, where and how, including attestations
- `references/platform-traps.md`: platform behaviours that break builds, with causes and fixes. Read before the first write
- `references/field-map.md`: tables, fields, look-up-by-name rules and the dictionary check

Read `platform-traps.md` and `field-map.md` before writing anything. Read the others at the step that names them.

## Final report

End with: instance and release; counts expected against counts found (entities, risks, controls, risk to control links); fields populated on each generated record type, and fields left empty with the reason; what Claude wrote and how each write was verified; what the human did; anything that was refused, reset or silently ignored; every item still marked unverified; and the next human step. Resuming a build in a new chat: read the instance to find the current step, not memory.

