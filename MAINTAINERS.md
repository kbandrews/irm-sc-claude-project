# Maintaining the IRM SC Assistant

This is the guide for whoever owns the shared Claude project. SCs who just use the project don't need it — point them to `README.md`.

---

## 1. What's in this package

| Path | What it is | Goes into the Claude project? |
|---|---|---|
| `project-instructions/project-instructions.md` | The project's instructions (system prompt) | Yes — paste into the project's instructions field |
| `project-knowledge/` | Every file the project reads: index, narratives, RFP references, setup guides, platform reference, product docs | Yes — upload all of it |
| `doc-sync/` | Script and config that rebuild the product doc files from ServiceNow's GitHub docs | No |
| `.github/workflows/sync-docs.yml` | Weekly automation that runs the doc sync and notifies you | No |
| `mcp-server/` | Optional Node.js bridge so Claude Desktop can operate on a demo instance | No — SCs install it locally |
| `README.md`, `MAINTAINERS.md`, `CHANGELOG.md` | Documentation for humans | No |

The project needs **no skills or plugins**. Everything Claude uses is in the instructions and the project knowledge files.

---

## 2. First-time setup of the shared project

1. Create a new Claude project (suggested name: IRM SC Assistant).
2. Paste the contents of `project-instructions/project-instructions.md` into the project's instructions.
3. Upload every file in `project-knowledge/`.
4. Share the project with the SC team. Give edit rights only to maintainers — anyone with edit rights can change the instructions and files for everyone.
5. Tell SCs two things (both are in `README.md`):
   - Put their personal context in their **Claude profile preferences** using `user-profile-template.md`. Never as a project file.
   - Turn on **web search** in their Claude settings. Without it, the live docs lookup doesn't work and Claude answers only from the project's doc files.

**Check it works:** start a chat in the project and ask "What SKUs are included in IRM Pro?" and then "Build me a TPRM demo narrative." The first should answer from `narrative-00`; the second should stop and ask the five intake questions before writing anything.

---

## 3. Keeping the product docs current

The product doc files (names start with `servicenow-`) come from ServiceNow's LLM-readable docs at `github.com/ServiceNow/ServiceNowDocs`, one branch per release family. That replaces the old process of downloading PDFs and converting them.

> **First run replaces the interim files.** The package ships with `servicenow-australia-governance-risk-compliance-enus.txt` and `servicenow-australia-intelligent-experiences-enus.txt`, built from PDFs dated 03/11/2026. After your first sync, upload the new `servicenow-docs-*.md` files and **delete those two .txt files** from the project — keeping both would give Claude two conflicting versions.

### Option A — Automated (recommended)

1. Push this whole package to a GitHub repository you control. Make sure Actions are enabled.
2. The workflow runs every Monday. Run it once by hand from the **Actions** tab (**Sync ServiceNow docs → Run workflow**) to do the first build.
3. When the docs have changed, the workflow:
   - attaches the rebuilt files to the run as an artifact (kept 60 days)
   - commits `doc-sync/state/manifest.json` so the next run knows what it last pulled
   - opens an issue listing which files changed and which topics were added or removed
4. When you get the issue: download the artifact, replace the matching `servicenow-docs-*` files (including `servicenow-docs-not-loaded.md`) in the Claude project, close the issue.

When nothing has changed, the workflow does nothing. Uploading to the Claude project is the one manual step — there's no supported way to push files into a project automatically.

### Option B — Manual

Needs Python 3.9+ and git.

```bash
python doc-sync/sync_docs.py
```

It prints `CHANGED` or `NO CHANGES`. On change, upload the files from `doc-sync/output/` to the project and read `doc-sync/state/CHANGES.md` for what moved. Monthly is a reasonable cadence.

### Tuning the doc files

Settings live in `doc-sync/docs-sync-config.json`.

- **Which publications** — `publications` lists the GitHub folders to pull. Default is `governance-risk-compliance` and `intelligent-experiences`, matching what the project had before. Others you could add: `now-intelligence` (Platform Analytics), `build-workflows` (Flow Designer), `conversational-interfaces` (Virtual Agent). Each adds size to the project; anything not loaded is still reachable through the live fetch chain.
- **File size** — `max_file_mb` splits a publication into `-part1`, `-part2`, … files on topic boundaries. Lower it if the project rejects a file.
- **Boilerplate** — `drop_section_headings` removes whole sections by heading. After the first run, skim an output file. If you see repeated navigation or "related" sections, add their headings here.
- **Which topics** — `filters` keeps the doc files within the project's knowledge capacity. Unfiltered, the two publications come to about 15 MB. Each publication can have an `include` list and an `exclude` list of rules. A rule matches on the topic's path (`glob`), its `product:` field, or its `breadcrumb:` field. A publication with no filter entry gets every topic. Rule syntax is in `doc-sync/README.md`. The current filters:
  - `governance-risk-compliance`: every product, minus the Configure sections, Classic UI / Classic workspace topics, Reference sections (table, role and property lists), Integrate sections (third-party integrations) and "installed with" / table-list topics. 1869 of 2510 topics, about 6.5 MB.
  - `intelligent-experiences`: only the current Super Intelligence Control Tower section (including AI Gateway and every `aict-*` topic), the GRC AI agents, and the publication's landing and overview pages. 415 of 2258 topics, about 1.3 MB. The legacy `ai-control-tower/` folder is left out; its breadcrumb is "Super Intelligence Control Tower (legacy)".

  When any topic is filtered out, the sync also writes `servicenow-docs-not-loaded.md`: the title and path of every left-out topic (2484 topics, about 330 KB). Upload it with the doc files. The project instructions tell Claude to fetch those topics live from GitHub automatically, using the path to build the raw URL, so the filters cut size without cutting what Claude can answer. If you remove every filter, the sync deletes the file and the change report tells you to remove it from the project.

  **Capacity:** at 1.37 MB, the Intelligent Experiences file used about 15% of the project's knowledge capacity, which puts the capacity at roughly 9 MB. The three doc files plus the other project files come to about 8.5 MB, roughly 93%. Before loosening a filter, check the new total still fits.

  After changing a filter, run `python doc-sync/sync_docs.py --force` and check the topic counts and sizes it prints.

  **Test the live fetch after any upload.** Ask the project one question per not-loaded area (a Configure step, a table or role name, an integration, a Now Assist feature outside AI Control Tower) and check the answer cites a live-fetched path. If Claude's fetch tool refuses the raw URLs it builds from the index, the instructions fall back to a search first; answers still work but take one more step.

The script was tested against a mock copy of the repo structure, not the live repo. Check the first real run's output before uploading it.

---

## 4. Release rollover (when a new family release becomes the baseline)

1. In `doc-sync/docs-sync-config.json`, change `branch` to the new release's branch name. The next run flags the rollover in its issue.
2. Search the instructions and project files for the old release name, in both cases (for example `Australia` and `australia`). Update:
   - the release baseline in `00-project-index.md`
   - the GitHub URLs and search pattern in the instructions' fetch chain and in `docs-fetch-reference.md`
   - "Australia release default" in the index's authoring principles
3. Re-check the SKU table in `narrative-00-how-to-use.md` and the licensing rules in the instructions against current packaging. Packaging changes are the highest-risk thing to get wrong.
4. Skim each narrative for renamed features, retired UI, and anything newly GA worth adding. Label release-specific features with their release.
5. Re-verify `platform-gotchas.md` and `AICT_field_reference_VERIFIED.md` on an upgraded demo instance. Table and field names do change.
6. Add an entry to `CHANGELOG.md`.

---

## 5. Changing content

**Add a narrative**
- Name it `narrative-0X-short-topic.md`.
- Open with an SKU-requirements block, like the existing narratives.
- Use the five-act structure: a realistic business crisis the prospect can put themselves into, not a feature walkthrough.
- Then update the trigger routing in `narrative-00-how-to-use.md`, the table in `00-project-index.md` Section 1, and the narrative list under "Demo Narrative Rules" in the instructions.

**Add a setup guide**
- Upload it.
- Add a row to the index.
- Add a trigger block under "Specialized Demo Topic Triggers" in the instructions, so Claude offers it without being asked.

**Update RFP references**
- Edit `common-rfp-questions.md` or `rating-edge-cases.md` directly.
- Keep ratings defensible. When a rating changes because of a release, say which release.

**Record a new platform behavior**
- Add it to `platform-gotchas.md` if it's specific.
- Add it to "Configuration Considerations" in the instructions if it applies broadly.

**Account-specific narratives** don't belong in the shared project — they name customers and colleagues. Adapt a base narrative in the chat instead.

After any change, update `CHANGELOG.md`.

---

## 6. Open items that need an owner

These were found while packaging and are not resolved:

| Item | Detail |
|---|---|
| Operational Resilience licensing conflict | The instructions' product list says OR is "included in IRM Professional and BCM Professional". The SKU-scoping section of the same instructions, and `narrative-00`, treat OR as an add-on to confirm. Resolve against current packaging and make all three agree. |
| Risk table conflict | `00-project-index.md` says to target `sn_risk_advanced_risk` for Advanced Risk records. Later demo-instance work found `sn_risk_risk` was the right table. Both places are flagged. Verify on a current instance and fix both. |
| Demo data guide incomplete | `demo-data-build-guide.md` refers to five companion files (intake-questions, phase-runbook, human-steps, platform-traps, field-map) that aren't in the package. Get them from the previous owner, or rewrite the guide as a standalone file. |
| MCP Scripted REST endpoint | `execute_action` and `run_background_script` need a Scripted REST endpoint at `/api/snc/claude_actions/execute` on each SC's instance. Its code isn't in this package, and the setup guide says so. Without it, SCs get four of the six tools. |
| MCP installer | A newer version of the MCP bridge with an interactive installer (`node setup.js`) was built for SC distribution. This package has the plain `index.js` and `package.json`. Swap in the installer version if you can get it. |
| RFP accuracy-guard file | An RFP accuracy checklist was used alongside the RFP workflow but isn't in the package. Its core rules are folded into the instructions' RFP hard rules. Add the full file if you get it. |
| Narrative 05 (RCM) | Referenced in `narrative-00` but never written. |
| AI Control Tower rename | The Australia docs now mostly call the product "Super Intelligence Control Tower", sometimes just "Control Tower". The SKU, the narratives and `AICT_field_reference_VERIFIED.md` say "AI Control Tower". The instructions now say the three names are the same product. Confirm the customer-facing name with product marketing / SSC, then update the narratives, index and instructions to match. |
| Live fetch from the not-loaded index | Untested in claude.ai. The instructions have Claude build raw GitHub URLs from `servicenow-docs-not-loaded.md` and fetch them directly. Some Claude fetch tools only open URLs that already appeared in the conversation or in search results. If so, the instructions' fallback (search by title first) still works, with one extra step. Run the live-fetch test in section 3 and record the result here. |

---

## 7. Deliberately left out

- Account-specific narratives and analyses (customer-named, with internal participants).
- The previous owner's personal profile, instance list and in-progress builds.
- `template-update-instructions.md` — its change has been applied to `user-profile-template.md`.
- Installed skills (`australia-*` doc skills, docs router, RFP skill). Their content now lives in the project as files: `docs-fetch-reference.md`, `rfp-response-workflow.md`, and the doc sync output.
