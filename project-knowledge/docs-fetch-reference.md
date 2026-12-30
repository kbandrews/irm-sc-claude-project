# Live Docs Fetch Reference — ServiceNow GitHub Docs

ServiceNow publishes LLM-optimized documentation in markdown on GitHub at
`github.com/ServiceNow/ServiceNowDocs`. The `australia` branch is the Australia
release family. This file documents the access pattern for that repo.

> **Why this exists**: servicenow.com/docs is a JavaScript SPA that returns
> no readable content to LLMs. The GitHub repo is the official LLM interface.
> The product documentation files in project knowledge come first. This fetch
> chain handles everything else and serves as a freshness fallback.

---

## How The Fetch Chain Actually Works

The repo is structured so that one search call gets you into a navigable
chain — you do NOT need the user to paste URLs.

| Step | Action | What you get back |
|---|---|---|
| 1 | `web_search` against the repo (one call) | Blob URLs for publication indexes and individual topic files |
| 2 | `web_fetch` a blob index URL with `text_content_token_limit: 5000+` | Full TOC of that publication as markdown, with `raw.githubusercontent.com` URLs for every topic file |
| 3 | `web_fetch` the specific topic's raw URL | Clean markdown content with YAML frontmatter — no GitHub HTML clutter |

### Critical token-limit note

Blob URL fetches return GitHub's navigation HTML **plus** the actual file
content. The nav HTML alone is roughly 1500–2000 tokens. Use
`text_content_token_limit: 5000` minimum, 8000 for large index files (some
indexes are 500+ lines and 100+ KB).

Raw URL fetches return clean markdown only — 2000 tokens is usually plenty.

---

## When to Use the Live Fetch Chain

**Check the product documentation files in project knowledge first** (names begin with `servicenow-`; each states its pull date at the top).

**Use the GitHub fetch chain when:**
- The project docs don't have the specific answer (coverage gap)
- The answer may have changed since the project docs' pull date (patch releases, new features)
- Topic is: platform administration, system properties, plugins, roles/ACLs,
  REST API, scripting APIs, application development, HCLS industry, release
  notes, GRC installation/entitlement, or any other publication area not loaded in the project

> Requires web search to be enabled in your Claude settings.

---

## Standard Fetch Pattern — 3 Steps

### Step 1: Targeted web search to surface a blob URL

Construct a search using keywords from the topic AND the publication folder.

```
web_search: ServiceNow ServiceNowDocs github australia [folder] [topic keywords]
```

**Examples:**
```
# Plugin activation:
ServiceNow ServiceNowDocs github australia platform-administration plugins activate

# GLideRecord scripting:
ServiceNow ServiceNowDocs github australia api-reference gliderecord query

# Risk Management config (gap not covered by the project docs):
ServiceNow ServiceNowDocs github australia governance-risk-compliance risk-management

# Release notes:
ServiceNow ServiceNowDocs github australia release-notes [feature name]
```

Scan results for `github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/[folder]/...`
URLs. These are usable in Step 2.

> **Often Step 1 is enough**: search snippets frequently contain the actual
> doc content you need. Read snippets first — if they answer the question,
> skip Steps 2 and 3.

### Step 2: Fetch the publication index (if needed)

If search surfaced an index URL or you know which publication you need, fetch
the index:

```
web_fetch:
  url: https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/[folder]/index.md
  text_content_token_limit: 5000   # 8000 for large indexes
```

Scroll past the GitHub navigation HTML at the top. The actual TOC starts
after the file metadata block (`title`, `locale`, `release`, `bundle`,
`doc_type: toc`). Each entry is a markdown link with a **full raw URL**:

```markdown
* [Activate a plugin](https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/australia/markdown/platform-administration/t_ActivateAPlugin.md)
```

### Step 3: Fetch the specific topic's raw URL

Pull the `raw.githubusercontent.com` URL from the index for the topic you need:

```
web_fetch:
  url: https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/australia/markdown/[folder]/[file].md
  text_content_token_limit: 2000   # most files are small
```

Returns clean markdown with YAML frontmatter (`title`, `description`,
`product`, `last_updated`, `breadcrumb`). Answer from this content.

---

## Publication Routing Table

| Topic Area | Folder | Index URL (for Step 2) |
|---|---|---|
| GRC / IRM / TPRM / Risk / Audit / BCM / OR / RCM | `governance-risk-compliance` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/governance-risk-compliance/index.md |
| AI Control Tower / Now Assist / AI experiences | `intelligent-experiences` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/intelligent-experiences/index.md |
| Flow Designer / subflows / actions / spokes | `build-workflows` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/build-workflows/index.md |
| Platform Analytics / Performance Analytics / Dashboards | `now-intelligence` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/now-intelligence/index.md |
| Virtual Agent / NLU / Conversational Interfaces | `conversational-interfaces` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/conversational-interfaces/index.md |
| Platform Administration / sys properties / plugins / roles | `platform-administration` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/platform-administration/index.md |
| REST API / scripting API / Table API / Batch API | `api-reference` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/api-reference/index.md |
| Application development / scripting / Business Rules / UI | `servicenow-platform` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/servicenow-platform/index.md |
| Core platform concepts / Now Platform fundamentals | `now-platform` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/now-platform/index.md |
| Healthcare & Life Sciences industry content | `healthcare-life-sciences` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/healthcare-life-sciences/index.md |
| Release notes (Australia) | `release-notes` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/release-notes/index.md |
| Security Management / SecOps | `security-management` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/security-management/index.md |
| Employee Service Management | `employee-service-management` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/employee-service-management/index.md |
| ITSM | `it-service-management` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/it-service-management/index.md |
| IT Asset Management | `it-asset-management` | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/it-asset-management/index.md |
| Full publication manifest | *(manifest)* | https://github.com/ServiceNow/ServiceNowDocs/blob/australia/llms.txt |

> Note: `llms.txt` uses relative paths (e.g., `markdown/governance-risk-compliance/index.md`),
> while publication index files use full `raw.githubusercontent.com` URLs.
> Prefer publication indexes for navigation; use `llms.txt` only to discover
> which publication folder a topic lives in.

---

## URL Pattern Reference

```
# Repo base:
https://github.com/ServiceNow/ServiceNowDocs/blob/australia/

# Manifest (full publication list, relative paths):
https://github.com/ServiceNow/ServiceNowDocs/blob/australia/llms.txt

# Publication index (returns full raw URLs):
https://github.com/ServiceNow/ServiceNowDocs/blob/australia/markdown/[folder]/index.md

# Specific topic file (raw markdown):
https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/australia/markdown/[folder]/[filename].md

# Topic in subfolder:
https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/australia/markdown/[folder]/[subfolder]/[filename].md
```

---

## Skip Steps When You Already Have the URL

- After Step 1 surfaces a specific topic blob URL: convert to raw URL by
  swapping `github.com/ServiceNow/ServiceNowDocs/blob/australia/` →
  `raw.githubusercontent.com/ServiceNow/ServiceNowDocs/australia/` and skip
  directly to Step 3.
- After Step 2 in a previous turn: the raw URL is already in your context;
  fetch it directly.

---

## Content Notes

- All files include YAML frontmatter: `title`, `description`, `locale`, `release`,
  `product`, `last_updated`, `breadcrumb`
- No images — repo is text/markdown only (images live on servicenow.com/docs for human readers)
- Content updated at least monthly (last confirmed: May 10, 2026 — Australia index files corrected)
- Branch `australia` = Australia release family (current default for this project)
- Other branches: `zurich`, `yokohama`, `xanadu` — only use if explicitly asked about a prior release
- Many publications use subfolders: `markdown/[folder]/[subfolder]/[file].md`
- Topic files include relative cross-links to related topics — resolve these against the publication folder root

---

## Relationship to Knowledge Hierarchy

The live fetch chain sits at **step 2** in the knowledge hierarchy:

1. Project knowledge files (ground truth — narratives, licensing notes, config facts, and the product documentation files)
2. **Live GitHub fetch chain** — gaps, freshness, platform/admin/API topics
3. SSC internal retrieval (competitive intel, customer stories), if connected
4. Live web search (last resort for anything not in 1–3)

> Do NOT fall back to searching docs.servicenow.com directly — it is a
> JavaScript SPA and returns no readable content to LLMs. Use the GitHub fetch chain instead.

---

## Changelog

- **2026-05-14**: Confirmed end-to-end fetch chain works as ServiceNow designed
  it. Earlier confusion about blob URLs returning "only HTML" was a token-limit
  artifact — the file content sits below GitHub's nav HTML and requires 5000+
  tokens to come through. Publication indexes return full raw URLs in their
  rendered content, making the chain navigable without user URL pasting.
