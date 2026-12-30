# doc-sync

Rebuilds the project's product documentation files from `github.com/ServiceNow/ServiceNowDocs`.

```bash
python doc-sync/sync_docs.py            # pull, build, compare with last run
python doc-sync/sync_docs.py --force    # rebuild even if nothing changed
python doc-sync/sync_docs.py --source-dir /path/to/ServiceNowDocs   # use a local checkout
```

- Output: `output/servicenow-docs-<publication>.md` — upload these to the Claude project.
- State: `state/manifest.json` (what was last pulled) and `state/CHANGES.md` (what changed). Commit `state/`. Don't commit `output/`.
- Config: `docs-sync-config.json` — branch, publications, size cap, boilerplate headings to drop.

Needs Python 3.9+ and git. See `MAINTAINERS.md` section 3 for the full process.
