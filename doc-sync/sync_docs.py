#!/usr/bin/env python3
"""
Build Claude project-knowledge files from ServiceNow's LLM-readable docs on GitHub.

Source: https://github.com/ServiceNow/ServiceNowDocs (one branch per release family)
Output: one trimmed Markdown file per publication, plus a manifest and a change report.

Usage:
  python sync_docs.py                       # clone/refresh the repo, build, compare to last run
  python sync_docs.py --source-dir PATH     # use an existing local checkout (offline/testing)
  python sync_docs.py --force               # rebuild output even if nothing changed

Requires Python 3.9+ and git. No other dependencies.
"""
import argparse
import datetime as dt
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/ServiceNow/ServiceNowDocs.git"
HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------- git

def git(args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stdout.strip()


def checkout(branch, publications, workdir):
    """Shallow, sparse clone of only the publication folders we need."""
    repo = workdir / "ServiceNowDocs"
    folders = [f"markdown/{p}" for p in publications]
    if not (repo / ".git").exists():
        workdir.mkdir(parents=True, exist_ok=True)
        git(["clone", "--depth", "1", "--filter=blob:none", "--sparse",
             "--branch", branch, REPO_URL, str(repo)])
    else:
        git(["fetch", "--depth", "1", "origin", branch], cwd=repo)
        git(["checkout", "-B", branch, "FETCH_HEAD"], cwd=repo)
    git(["sparse-checkout", "set", *folders], cwd=repo)
    return repo


def commit_of(repo):
    try:
        return git(["rev-parse", "HEAD"], cwd=repo)
    except Exception:
        return "local"


# ---------------------------------------------------------------- ordering

LINK_RE = re.compile(r"\]\(([^)\s]+?\.md)(?:#[^)]*)?\)")


def ordered_topics(pub_dir, publication, exclude):
    """Topic files in index.md order, then any unreferenced files alphabetically."""
    all_files = sorted(p.relative_to(pub_dir).as_posix()
                       for p in pub_dir.rglob("*.md"))
    all_set = set(all_files)
    ordered, seen = [], set()
    index = pub_dir / "index.md"
    if index.exists():
        # Links appear as .../markdown/<publication>/x.md or .../markdown/<branch>/<publication>/x.md
        marker = re.compile(rf"/markdown/(?:[^/]+/)?{re.escape(publication)}/(.+)$")
        for target in LINK_RE.findall(index.read_text(encoding="utf-8", errors="replace")):
            m = marker.search(target)
            rel = m.group(1) if m else target.lstrip("./")
            if rel in all_set and rel not in seen:
                ordered.append(rel)
                seen.add(rel)
    ordered += [f for f in all_files if f not in seen]
    return [f for f in ordered if Path(f).name not in exclude]


# ---------------------------------------------------------------- filters

RULE_KEYS = {"glob", "product", "breadcrumb"}


def frontmatter_fields(raw):
    """The frontmatter fields filters can match: product and breadcrumb, as raw text.
    breadcrumb is the list without its brackets, innermost first, comma-separated."""
    fields = {}
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return fields
    for key in ("product", "breadcrumb"):
        f = re.search(rf"^{key}:\s*(.*?)\s*$", m.group(1), re.M)
        if f:
            value = f.group(1).strip().strip("'\"")
            if key == "breadcrumb" and value.startswith("[") and value.endswith("]"):
                value = value[1:-1].strip()
            fields[key] = value
    return fields


def rule_matches(rule, rel, fields):
    """All keys in a rule must match. Values are shell-style globs, case-sensitive."""
    for key, pattern in rule.items():
        value = rel if key == "glob" else fields.get(key)
        if value is None or not fnmatch.fnmatchcase(value, pattern):
            return False
    return True


def check_filters(cfg):
    filters = cfg.get("filters", {})
    for pub, spec in filters.items():
        if pub not in cfg["publications"]:
            raise SystemExit(f"filters: '{pub}' is not in publications")
        for side in spec:
            if side not in ("include", "exclude"):
                raise SystemExit(f"filters.{pub}: unknown key '{side}' (use include / exclude)")
            for rule in spec[side]:
                bad = set(rule) - RULE_KEYS if isinstance(rule, dict) else {"(not an object)"}
                if bad or not rule:
                    raise SystemExit(f"filters.{pub}.{side}: bad rule {rule!r} "
                                     f"(keys allowed: {', '.join(sorted(RULE_KEYS))})")


def keep_topic(spec, rel, fields):
    """No include list means everything is included. Exclude is applied after include."""
    include, exclude = spec.get("include") or [], spec.get("exclude") or []
    if include and not any(rule_matches(r, rel, fields) for r in include):
        return False
    return not any(rule_matches(r, rel, fields) for r in exclude)


# ---------------------------------------------------------------- cleaning

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
TITLE_RE = re.compile(r"^title:\s*['\"]?(.*?)['\"]?\s*$", re.M)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
OMITTED_RE = re.compile(r"\\?\[Omitted (?:image|video)[^\]]*\\?\]\s*(?:Alt text:\s*)?", re.I)
LINK_TEXT_RE = re.compile(r"(?<!!)\[([^\]]+)\]\([^)]*\)")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
BR_RE = re.compile(r"<br\s*/?>", re.I)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def drop_sections(text, headings):
    """Remove sections whose heading matches one of `headings`, up to the next
    heading of the same or higher level."""
    if not headings:
        return text
    wanted = {h.lower() for h in headings}
    out, skip_level = [], None
    for line in text.split("\n"):
        m = HEADING_RE.match(line)
        if m:
            level, title = len(m.group(1)), m.group(2).strip().lower()
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and title in wanted:
                skip_level = level
                continue
        if skip_level is None:
            out.append(line)
    return "\n".join(out)


def clean(raw, cfg):
    title = None
    m = FRONTMATTER_RE.match(raw)
    if m:
        t = TITLE_RE.search(m.group(1))
        title = t.group(1).strip() if t else None
        raw = raw[m.end():]
    text = COMMENT_RE.sub("", raw)
    text = IMAGE_RE.sub("", text)
    text = OMITTED_RE.sub("", text)
    text = LINK_TEXT_RE.sub(r"\1", text)
    text = BR_RE.sub(" ", text)
    text = drop_sections(text, cfg.get("drop_section_headings", []))
    text = "\n".join(l.rstrip() for l in text.split("\n"))
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if title and not text.startswith("#"):
        text = f"# {title}\n\n{text}"
    return text


# ---------------------------------------------------------------- build

def build_publication(repo, publication, cfg, commit, pulled):
    pub_dir = repo / "markdown" / publication
    if not pub_dir.is_dir():
        raise SystemExit(f"Publication folder not found: markdown/{publication} "
                         f"(check the name and branch '{cfg['branch']}')")
    available = ordered_topics(pub_dir, publication, set(cfg.get("exclude_files", [])))
    spec = cfg.get("filters", {}).get(publication)
    topics, bodies, omitted = [], [], []
    for rel in available:
        raw = (pub_dir / rel).read_text(encoding="utf-8", errors="replace")
        fields = frontmatter_fields(raw)
        if spec and not keep_topic(spec, rel, fields):
            omitted.append((rel, topic_title(raw, rel), fields.get("breadcrumb", "")))
            continue
        topics.append(rel)
        body = clean(raw, cfg)
        if body:
            bodies.append(f"{body}\n\nSource: markdown/{publication}/{rel}")
    content_hash = hashlib.sha256("\n\n".join(bodies).encode()).hexdigest()

    subset_note = ""
    if len(topics) < len(available):
        nl_file = f"{cfg.get('file_prefix', 'servicenow-docs')}-not-loaded.md"
        subset_note = (f"This file is a filtered subset: {len(topics)} of {len(available)} topics in the "
                       f"publication. The other topics are listed with their paths in {nl_file}: "
                       f"fetch them live from GitHub rather than answering without them.\n")
    header = (f"# ServiceNow product documentation — {publication} ({cfg['branch']})\n\n"
              f"Pulled {pulled} from github.com/ServiceNow/ServiceNowDocs, "
              f"branch {cfg['branch']}, commit {commit[:12]}. {len(bodies)} topics.\n"
              + subset_note +
              f"Generated by doc-sync/sync_docs.py — do not edit by hand. "
              f"For anything newer than the pull date, use the live GitHub fetch chain.\n")

    # Split on topic boundaries if a file would exceed the size cap.
    cap = int(cfg.get("max_file_mb", 10) * 1024 * 1024)
    parts, current, size = [], [], 0
    for b in bodies:
        piece = b + "\n\n---\n\n"
        if current and size + len(piece.encode()) > cap:
            parts.append(current)
            current, size = [], 0
        current.append(piece)
        size += len(piece.encode())
    if current:
        parts.append(current)

    base = f"{cfg.get('file_prefix', 'servicenow-docs')}-{publication}"
    files = []
    for i, chunk in enumerate(parts, 1):
        name = f"{base}.md" if len(parts) == 1 else f"{base}-part{i}.md"
        part_note = "" if len(parts) == 1 else f"\nPart {i} of {len(parts)}.\n"
        files.append((name, header + part_note + "\n---\n\n" + "".join(chunk)))
    return {"hash": content_hash, "topics": topics, "available": len(available), "files": files,
            "omitted": omitted}


def topic_title(raw, rel):
    m = FRONTMATTER_RE.match(raw)
    t = TITLE_RE.search(m.group(1)) if m else None
    return t.group(1).strip() if t and t.group(1).strip() else Path(rel).stem


def build_not_loaded(results, cfg, commit, pulled):
    """Lookup index of every topic the filters left out, so Claude can fetch it
    straight from GitHub by path. Returns (hash, count, content) or None."""
    raw_base = f"https://raw.githubusercontent.com/ServiceNow/ServiceNowDocs/{cfg['branch']}/markdown/"
    sections, count = [], 0
    for pub, result in results.items():
        if not result["omitted"]:
            continue
        count += len(result["omitted"])
        # Drop the breadcrumb tail every topic shares (the publication root) and
        # list each breadcrumb once, in first-seen (index) order.
        crumbs = [bc for _, _, bc in result["omitted"] if bc]
        tail = os.path.commonprefix([c[::-1] for c in crumbs])[::-1] if crumbs else ""
        if not all(c == tail or c.endswith(", " + tail) for c in crumbs):
            tail = tail.split(", ", 1)[1] if ", " in tail else ""
        groups = {}
        for rel, title, bc in result["omitted"]:
            short = bc[:-len(tail)].rstrip(", ") if tail and bc.endswith(tail) else bc
            groups.setdefault(short or "(top level)", []).append(f"- {title.replace(chr(92), '')} — {pub}/{rel}")
        lines = [f"## {pub}: {len(result['omitted'])} of {result['available']} topics not loaded\n",
                 f"Fetch any topic below as {raw_base}<path>"
                 + (f"\nBreadcrumbs below are innermost first and all sit under: {tail}" if tail else "") + "\n"]
        for short, items in groups.items():
            lines.append(f"\n### In: {short.replace(chr(92), '')}\n")
            lines.extend(items)
        sections.append("\n".join(lines))
    if not sections:
        return None
    body = "\n\n".join(sections) + "\n"
    example = next(f"{p}/{r['omitted'][0][0]}" for p, r in results.items() if r["omitted"])
    header = (f"# ServiceNow docs NOT loaded in this project — fetch index ({cfg['branch']})\n\n"
              f"Pulled {pulled} from github.com/ServiceNow/ServiceNowDocs, branch {cfg['branch']}, "
              f"commit {commit[:12]}.\n"
              f"These {count} topics exist in the official docs but are NOT in the project's "
              f"servicenow-docs-*.md files. Do not answer them from memory. Fetch the topic live:\n\n"
              f"    {raw_base}<path>\n\n"
              f"where <path> is the text after the dash, for example {raw_base}{example}\n\n"
              f"Publications not listed here are not loaded at all: use the routing table in "
              f"docs-fetch-reference.md.\n"
              f"Generated by doc-sync/sync_docs.py — do not edit by hand.\n\n---\n\n")
    return hashlib.sha256(body.encode()).hexdigest(), count, header + body


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=str(HERE / "docs-sync-config.json"))
    ap.add_argument("--out", default=str(HERE / "output"), help="where generated doc files go")
    ap.add_argument("--state", default=str(HERE / "state"), help="where manifest.json and CHANGES.md go")
    ap.add_argument("--workdir", default=str(HERE / ".cache"), help="where the repo is cloned")
    ap.add_argument("--source-dir", help="existing checkout root (contains markdown/); skips git")
    ap.add_argument("--force", action="store_true", help="write output even if nothing changed")
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    pubs = cfg["publications"]
    check_filters(cfg)
    out, state = Path(args.out), Path(args.state)
    out.mkdir(parents=True, exist_ok=True)
    state.mkdir(parents=True, exist_ok=True)

    repo = Path(args.source_dir) if args.source_dir else checkout(cfg["branch"], pubs, Path(args.workdir))
    commit = commit_of(repo)
    pulled = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    manifest_path = state / "manifest.json"
    previous = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    prev_pubs = previous.get("publications", {})
    branch_changed = previous.get("branch") not in (None, cfg["branch"])

    manifest = {"branch": cfg["branch"], "commit": commit, "pulled": pulled, "publications": {}}
    report, changed_any = [], False
    results = {}

    for pub in pubs:
        result = results[pub] = build_publication(repo, pub, cfg, commit, pulled)
        prev = prev_pubs.get(pub, {})
        changed = branch_changed or prev.get("hash") != result["hash"]
        changed_any |= changed
        manifest["publications"][pub] = {
            "hash": result["hash"],
            "topics": result["topics"],
            "available_topics": result["available"],
            "files": [n for n, _ in result["files"]],
            "bytes": sum(len(c.encode()) for _, c in result["files"]),
        }
        if changed or args.force:
            for stale in out.glob(f"{cfg.get('file_prefix', 'servicenow-docs')}-{pub}*.md"):
                stale.unlink()
            for name, content in result["files"]:
                (out / name).write_text(content, encoding="utf-8")
        if changed:
            old, new = set(prev.get("topics", [])), set(result["topics"])
            added, removed = sorted(new - old), sorted(old - new)
            mb = manifest["publications"][pub]["bytes"] / 1024 / 1024
            report.append(f"## {pub}\n\nFiles: {', '.join(manifest['publications'][pub]['files'])} ({mb:.1f} MB)\n")
            if prev:
                report.append(f"Topics added: {len(added)} · removed: {len(removed)} · "
                              f"edited topics are not itemized.\n")
                for label, items in (("Added", added), ("Removed", removed)):
                    if items:
                        report.append(f"\n**{label}:**\n" + "\n".join(f"- {t}" for t in items[:200])
                                      + ("\n- …" if len(items) > 200 else "") + "\n")
            else:
                report.append("First run for this publication.\n")
            report.append("")

    for gone in sorted(set(prev_pubs) - set(pubs)):
        changed_any = True
        report.append(f"## {gone}\n\nRemoved from config — delete its file(s) from the Claude project.\n")

    # Fetch index of filtered-out topics.
    nl_name = f"{cfg.get('file_prefix', 'servicenow-docs')}-not-loaded.md"
    nl = build_not_loaded(results, cfg, commit, pulled)
    prev_nl = previous.get("not_loaded") or {}
    if nl:
        nl_hash, nl_count, nl_content = nl
        manifest["not_loaded"] = {"file": nl_name, "hash": nl_hash, "topics": nl_count,
                                  "bytes": len(nl_content.encode())}
        nl_changed = branch_changed or prev_nl.get("hash") != nl_hash
        if nl_changed or args.force:
            (out / nl_name).write_text(nl_content, encoding="utf-8")
        if nl_changed:
            changed_any = True
            report.append(f"## Not-loaded fetch index\n\nFile: {nl_name} ({nl_count} topics, "
                          f"{len(nl_content.encode())/1024:.0f} KB)\n")
    else:
        if (out / nl_name).exists():
            (out / nl_name).unlink()
        if prev_nl:
            changed_any = True
            report.append(f"## Not-loaded fetch index\n\nNo filtered topics any more — delete "
                          f"{prev_nl.get('file', nl_name)} from the Claude project.\n")

    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    if changed_any:
        intro = (f"# ServiceNow docs changed — refresh project knowledge\n\n"
                 f"Branch `{cfg['branch']}`, commit `{commit[:12]}`, pulled {pulled}.\n"
                 + ("\n**Branch changed since the last run** — this is a release rollover. "
                    "Work through the release-rollover checklist in MAINTAINERS.md.\n" if branch_changed else "")
                 + "\nReplace the matching `servicenow-` files in the Claude project with the files listed below.\n\n")
        (state / "CHANGES.md").write_text(intro + "\n".join(report), encoding="utf-8")
    elif (state / "CHANGES.md").exists():
        (state / "CHANGES.md").unlink()
    print(("CHANGED" if changed_any else "NO CHANGES") + f" — commit {commit[:12]}")
    for pub, info in manifest["publications"].items():
        print(f"  {pub}: {len(info['topics'])} of {info['available_topics']} topics, {info['bytes']/1024/1024:.1f} MB -> {', '.join(info['files'])}")
    if "not_loaded" in manifest:
        info = manifest["not_loaded"]
        print(f"  not loaded: {info['topics']} topics indexed, {info['bytes']/1024:.0f} KB -> {info['file']}")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a") as fh:
            fh.write(f"changed={'true' if changed_any else 'false'}\n")


if __name__ == "__main__":
    sys.exit(main())
