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
    topics, bodies = [], []
    for rel in available:
        raw = (pub_dir / rel).read_text(encoding="utf-8", errors="replace")
        if spec and not keep_topic(spec, rel, frontmatter_fields(raw)):
            continue
        topics.append(rel)
        body = clean(raw, cfg)
        if body:
            bodies.append(f"{body}\n\nSource: markdown/{publication}/{rel}")
    content_hash = hashlib.sha256("\n\n".join(bodies).encode()).hexdigest()

    subset_note = ""
    if len(topics) < len(available):
        subset_note = (f"This file is a filtered subset: {len(topics)} of {len(available)} topics in the "
                       f"publication. Topics not in this file are reachable through the live GitHub fetch chain.\n")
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
    return {"hash": content_hash, "topics": topics, "available": len(available), "files": files}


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

    for pub in pubs:
        result = build_publication(repo, pub, cfg, commit, pulled)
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

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a") as fh:
            fh.write(f"changed={'true' if changed_any else 'false'}\n")


if __name__ == "__main__":
    sys.exit(main())
