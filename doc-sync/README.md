# doc-sync

Rebuilds the project's product documentation files from `github.com/ServiceNow/ServiceNowDocs`.

```bash
python doc-sync/sync_docs.py            # pull, build, compare with last run
python doc-sync/sync_docs.py --force    # rebuild even if nothing changed
python doc-sync/sync_docs.py --source-dir /path/to/ServiceNowDocs   # use a local checkout
```

- Output: `output/servicenow-docs-<publication>.md`, plus `output/servicenow-docs-not-loaded.md` when any filter leaves topics out — upload all of them to the Claude project.
- State: `state/manifest.json` (what was last pulled) and `state/CHANGES.md` (what changed). Commit `state/`. Don't commit `output/`.
- Config: `docs-sync-config.json` — branch, publications, size cap, boilerplate headings to drop, per-publication filters.

## Filters

`filters` picks which topics of a publication go into its output file. Without a `filters` entry, a publication gets every topic.

```json
"filters": {
  "intelligent-experiences": {
    "include": [{"glob": "aict-*.md"}, {"breadcrumb": "*, Super Intelligence Control Tower, Enable AI experiences"}],
    "exclude": [{"product": "Knowledge Graph"}]
  }
}
```

- `include`: a topic is kept if it matches any rule. Leave it out to start from all topics.
- `exclude`: applied after `include`. A topic is dropped if it matches any rule.
- Each rule is an object with one or more keys. A topic matches only if every key in the rule matches.
  - `glob`: the topic's path inside the publication folder, e.g. `aict-*.md` or `ai-control-tower/*`.
  - `product`: the `product:` frontmatter field. Only topics in subfolders have one.
  - `breadcrumb`: the `breadcrumb:` frontmatter field without its brackets, exactly as written: innermost first, comma-separated. For example `Configure, Super Intelligence Control Tower, Enable AI experiences`. Most top-level topics have no `product:`, so this is the way to select them.
- Values are shell-style globs (`*`, `?`) and case-sensitive. A topic without the field doesn't match that rule.
- To match a breadcrumb element anywhere, you need two rules: `Reference, *` for the innermost position and `*, Reference, *` for any other. A section title can contain commas, as in `Governance, Risk, and Compliance`, so write it out in full.
- A misspelled key or a publication not in `publications` stops the run with an error.
- A filtered file says in its header how many of the publication's topics it holds. The `Source:` line under each topic gives its path, which is what `glob` matches.
- Every topic a filter leaves out is listed in `servicenow-docs-not-loaded.md` as `- <title> — <publication>/<path>`, grouped under its breadcrumb. Claude fetches those live from `https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/<branch>/markdown/<publication>/<path>`. The manifest records the index under `not_loaded`, and a change to it counts as a change.

To try a pattern before running a sync, look at a topic's frontmatter in `.cache/ServiceNowDocs/markdown/<publication>/`.

Needs Python 3.9+ and git. See `MAINTAINERS.md` section 3 for the full process.
