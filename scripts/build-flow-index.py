#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Builds the flow index on the homepage from the sector.yaml files.

The README and the landing page (index.html) list every flow in one table:
sector with its NOGA division, use case family, flow and status. The table is
generated, so a flow added to a sector.yaml appears on both pages without
anyone editing them. The generated part sits between two markers:

  <!-- flow-index:start --> ... <!-- flow-index:end -->

  python3 scripts/build-flow-index.py            rewrite README.md and index.html
  python3 scripts/build-flow-index.py --check    exit 1 if either is out of date
  python3 scripts/build-flow-index.py --html OUT write the landing page to OUT only

A flow links to its file: the Markdown file whose front matter carries the
flow id, else an SVG whose name matches the flow title, else the family
directory, else the sector directory.
"""

import html
import os
import re
import sys
import urllib.parse

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/DIDAS-swiss/Trust-Flow-Diagram-Repository"
START, END = "<!-- flow-index:start -->", "<!-- flow-index:end -->"
STATUS = {
    "draft": "Draft", "specified": "Specified", "roadmap": "Roadmap", "partial": "Partial",
    "implemented": "Implemented", "in-progress": "In progress", "stable": "Stable",
}
# Sectors with an interactive LikeC4 diagram on the published site.
SITE_DIAGRAM = {"basic-flow": "basic-flow/", "health": "health/"}


STOP = {"and", "the", "of", "at", "for", "a", "an"}


def norm(text):
    """Lower-case letters and digits only, without filler words, for name matching."""
    words = re.sub(r"[^a-z0-9]+", " ", text.lower()).split()
    return "".join(w for w in words if w not in STOP)


def front_matter_ids(sector_dir):
    """Flow id -> path of the Markdown file whose front matter carries it."""
    found = {}
    for base, _, files in os.walk(sector_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            m = re.match(r"---\n(.*?)\n---", text, re.S)
            if m:
                ident = re.search(r"^id:\s*(\S+)", m.group(1), re.M)
                if ident:
                    found[ident.group(1)] = path
    return found


def locate(sector_dir, family, flow, ids):
    if flow["id"] in ids:
        return ids[flow["id"]]
    family_dir = os.path.join(sector_dir, family["directory"]) if family.get("directory") else sector_dir
    if os.path.isdir(family_dir):
        wanted = norm(flow.get("title", flow["id"]))
        for name in sorted(os.listdir(family_dir)):
            if name.endswith(".svg") and wanted and (wanted in norm(name[:-4]) or norm(name[:-4]) in wanted):
                return os.path.join(family_dir, name)
        return family_dir
    return sector_dir


def load():
    """Sectors in display order: the reference model first, then by NOGA division."""
    sectors = []
    for name in sorted(os.listdir(ROOT)):
        path = os.path.join(ROOT, name, "sector.yaml")
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        data["_dir"] = name
        sectors.append(data)
    sectors.sort(key=lambda s: (0 if s.get("reference_model") else 1,
                                int((s.get("noga") or {}).get("division") or 0), s["_dir"]))
    rows = []
    for s in sectors:
        sector_dir = os.path.join(ROOT, s["_dir"])
        ids = front_matter_ids(sector_dir)
        noga = s.get("noga") or {}
        for fam in s.get("families") or []:
            for flow in fam.get("flows") or []:
                rows.append({
                    "sector": s.get("title", s["_dir"]),
                    "sector_dir": s["_dir"],
                    "noga": noga.get("division"),
                    "noga_title": noga.get("division_title", ""),
                    "family": fam.get("title", fam["id"]),
                    "flow": flow.get("title", flow["id"]),
                    "status": STATUS.get(flow.get("status") or fam.get("status"), flow.get("status") or fam.get("status") or ""),
                    "path": os.path.relpath(locate(sector_dir, fam, flow, ids), ROOT),
                })
    return rows


def quote(path):
    return "/".join(urllib.parse.quote(p) for p in path.split(os.sep))


def markdown(rows):
    out = ["| Sector | NOGA | Use case family | Flow | Status |", "| --- | --- | --- | --- | --- |"]
    last = None
    for r in rows:
        first = (r["sector"], r["family"]) != last
        sector = f"[{r['sector']}](./{quote(r['sector_dir'])})" if first else ""
        noga = (r["noga"] or "Reference") if first else ""
        family = r["family"] if first else ""
        out.append(f"| {sector} | {noga} | {family} | [{r['flow']}](./{quote(r['path'])}) | {r['status']} |")
        last = (r["sector"], r["family"])
    out.append("")
    out.append(f"{len(rows)} flows. Generated from the `sector.yaml` files by "
               "`scripts/build-flow-index.py`; do not edit the table by hand.")
    return "\n".join(out)


def html_table(rows):
    e = html.escape
    out = ['<div class="flow-index">', '<table>', '<thead><tr><th>Sector</th><th>NOGA</th>'
           '<th>Use case family</th><th>Flow</th><th>Status</th></tr></thead>', '<tbody>']
    groups = {}
    for r in rows:
        groups.setdefault((r["sector"], r["family"]), []).append(r)
    seen_sector = set()
    for (sector, family), items in groups.items():
        r0 = items[0]
        for i, r in enumerate(items):
            kind = "blob" if os.path.isfile(os.path.join(ROOT, r["path"])) else "tree"
            link = f"{REPO}/{kind}/main/{quote(r['path'])}"
            cells = []
            if i == 0:
                label = e(sector)
                extra = ""
                if r0["sector_dir"] in SITE_DIAGRAM and sector not in seen_sector:
                    extra = f' <a class="diagram" href="{SITE_DIAGRAM[r0["sector_dir"]]}">Interactive diagram</a>'
                seen_sector.add(sector)
                title = f' title="NOGA 2025 division {e(str(r0["noga"]))}, {e(r0["noga_title"])}"' if r0["noga"] else ""
                cells.append(f'<td rowspan="{len(items)}"><a href="{REPO}/tree/main/{quote(r0["sector_dir"])}">{label}</a>{extra}</td>')
                cells.append(f'<td rowspan="{len(items)}"{title}>{e(str(r0["noga"] or "Reference"))}</td>')
                cells.append(f'<td rowspan="{len(items)}">{e(family)}</td>')
            cells.append(f'<td><a href="{link}">{e(r["flow"])}</a></td>')
            cells.append(f'<td><span class="status">{e(r["status"])}</span></td>')
            out.append("<tr>" + "".join(cells) + "</tr>")
    out += ["</tbody>", "</table>", "</div>",
            f'<p class="section-note">{len(rows)} flows, generated from the sector metadata.</p>']
    return "\n".join(out)


def splice(text, block, path):
    if START not in text or END not in text:
        sys.exit(f"{path}: markers {START} and {END} not found")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{block}\n{END}{tail}"


def main(argv):
    rows = load()
    targets = {"README.md": markdown(rows), "index.html": html_table(rows)}
    if "--html" in argv:
        out = argv[argv.index("--html") + 1]
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
            text = splice(f.read(), targets["index.html"], "index.html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        return 0
    stale = []
    for name, block in targets.items():
        path = os.path.join(ROOT, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        new = splice(text, block, name)
        if new != text:
            stale.append(name)
            if "--check" not in argv:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
    if "--check" in argv and stale:
        print("Out of date: " + ", ".join(stale) + ". Run python3 scripts/build-flow-index.py")
        return 1
    print(("Updated: " + ", ".join(stale)) if stale else "Flow index is up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
