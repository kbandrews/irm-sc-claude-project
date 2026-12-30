# Changelog

## 2026-12-30 — Automatic live fetch for docs not loaded

- The GRC doc file also drops its Configure sections and Classic UI / Classic workspace topics, to fit the project's knowledge capacity: 1869 of 2510 topics, about 6.5 MB.
- `doc-sync` now writes `servicenow-docs-not-loaded.md`, a title → path index of all 2484 topics the filters leave out (about 330 KB).
- The project instructions, `docs-fetch-reference.md` and the index have a coverage map and rules to fetch live automatically:
  - for Configure / install steps, Classic UI, table / role / property names, integrations and non-AICT Now Assist topics;
  - for anything in the not-loaded index or not clearly answered by the project files;
  - and before ever calling a feature undocumented.
  - The fast path fetches the raw URL straight from the index, with search as the fallback. Answers say whether they came from a project file or a live fetch.
- `rfp-response-workflow.md` says to fetch integrations, Configure steps and reference topics live before rating.
- Moved the product-naming note in the instructions out of the middle of the solution-area list.

## 2026-12-30 — Doc sync filters

- `doc-sync` has per-publication `include` / `exclude` filters that match on path glob, `product:` or `breadcrumb:`. A publication without a filter gets every topic.
- The doc files are now about 9.2 MB in total, down from 15.9 MB:
  - `governance-risk-compliance` drops its Reference, Integrate and installed-components topics.
  - `intelligent-experiences` keeps only current Super Intelligence Control Tower (with AI Gateway), the GRC AI agents, and its landing pages.
- The instructions now say that "AI Control Tower", "Super Intelligence Control Tower" and "Control Tower" are the same product. The rename is logged as an open item.
- The index describes the Intelligent Experiences doc file as a subset.

## 2026-12-30 — Handoff package

- Packaged for a new maintainer as a self-contained shared project. No skills or plugins required.
- Project instructions rewritten.
  - Knowledge hierarchy now uses the project's doc files, then the live GitHub fetch chain. Skill references removed.
  - Added a personal-context section, MCP and demo-data triggers, and the RFP fabrication pre-flight.
- Index rewritten for the new file set. Personal profiles moved to profile preferences only.
- Skill files converted to project files:
  - `rfp-response-workflow.md` (was `SKILL.md`)
  - `docs-fetch-reference.md` (was `sn-github-docs-router-SKILL.md`)
  - `demo-data-build-guide.md` (was `Demo_Data-Entity-Risks-Controls_Skill.md`)
- Narrative 04 genericized to a health plan scenario (`narrative-04-health-plan-connected-platform.md`).
- Personal and instance references removed from narrative-00, narrative-06 and the MCP setup guide.
- Added `platform-gotchas.md`.
- Added the `snc_basic_auth_api_access` check to the MCP 401 troubleshooting.
- Applied the pending MCP callout to `user-profile-template.md`. Removed the option to upload profiles as project files.
- Added `doc-sync/` and a weekly GitHub Action, replacing the PDF → .txt process.
- Removed account-specific narratives and analyses.
