#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Builds the flow index on the homepage from the sector.yaml files.

The README and the landing page (index.html) list every flow in one table:
sector with its NOGA division, use case family, flow, stage and implementation. The table is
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
STAGES = {"draft": "Draft", "reviewed": "Reviewed", "reference": "Reference", "deprecated": "Deprecated"}
IMPLEMENTATION = {"none": "None", "design": "Design", "prototype": "Prototype",
                  "pilot": "Pilot", "production": "Production"}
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
                    "stage": flow.get("stage") or "",
                    "implementation": flow.get("implementation") or "",
                    "path": os.path.relpath(locate(sector_dir, fam, flow, ids), ROOT),
                })
    return rows


def quote(path):
    return "/".join(urllib.parse.quote(p) for p in path.split(os.sep))


def markdown(rows):
    out = ["| Sector | NOGA | Use case family | Flow | Stage | Implementation |", "| --- | --- | --- | --- | --- | --- |"]
    last = None
    for r in rows:
        first = (r["sector"], r["family"]) != last
        sector = f"[{r['sector']}](./{quote(r['sector_dir'])})" if first else ""
        noga = (r["noga"] or "Reference") if first else ""
        family = r["family"] if first else ""
        out.append(f"| {sector} | {noga} | {family} | [{r['flow']}](./{quote(r['path'])}) | {STAGES.get(r['stage'], r['stage'])} | {IMPLEMENTATION.get(r['implementation'], r['implementation'])} |")
        last = (r["sector"], r["family"])
    out.append("")
    out.append("Stage and implementation are defined in [GOVERNANCE.md](./GOVERNANCE.md).")
    out.append("")
    out.append(f"{len(rows)} flows. Generated from the `sector.yaml` files by "
               "`scripts/build-flow-index.py`; do not edit the table by hand.")
    return "\n".join(out)


def html_table(rows):
    """Landing page table: a header row per sector, then family, flow and status.

    On narrow screens the stylesheet stacks each row, so the table needs no
    sideways scrolling on a phone.
    """
    e = html.escape
    counts = {}
    for r in rows:
        counts[r["stage"]] = counts.get(r["stage"], 0) + 1
    sectors = []
    for r in rows:
        if not sectors or sectors[-1][0] != r["sector_dir"]:
            sectors.append((r["sector_dir"], []))
        sectors[-1][1].append(r)

    out = ['<div class="flow-summary">',
           f'<span class="flow-total"><strong>{len(rows)}</strong> flows in '
           f'<strong>{len(sectors)}</strong> sectors</span>',
           '<span class="flow-legend">']
    for key, label in STAGES.items():
        if key in counts:
            out.append(f'<span class="status stage-{key}">{e(label)} {counts[key]}</span>')
    out += ['</span>', '</div>', '<div class="flow-index">', '<table>',
            '<thead><tr><th scope="col">Use case family</th><th scope="col">Flow</th>'
            '<th scope="col">Stage</th><th scope="col">Implementation</th></tr></thead>']
    for sector_dir, items in sectors:
        r0 = items[0]
        noga = (f'<span class="noga" title="NOGA 2025 division {e(str(r0["noga"]))}: {e(r0["noga_title"])}">'
                f'NOGA {e(str(r0["noga"]))}</span>') if r0["noga"] else '<span class="noga">Reference model</span>'
        extra = ""
        if sector_dir in SITE_DIAGRAM:
            extra = f'<a class="diagram" href="{SITE_DIAGRAM[sector_dir]}">Interactive diagram</a>'
        n = len(items)
        out.append(f'<tbody class="sector">')
        out.append(f'<tr class="sector-head"><th colspan="4" scope="rowgroup">'
                   f'<a href="{REPO}/tree/main/{quote(sector_dir)}">{e(r0["sector"])}</a>'
                   f'{noga}<span class="count">{n} flow{"s" if n != 1 else ""}</span>{extra}</th></tr>')
        families = []
        for r in items:
            if not families or families[-1][0] != r["family"]:
                families.append((r["family"], []))
            families[-1][1].append(r)
        for family, flows in families:
            for i, r in enumerate(flows):
                kind = "blob" if os.path.isfile(os.path.join(ROOT, r["path"])) else "tree"
                link = f"{REPO}/{kind}/main/{quote(r['path'])}"
                cells = []
                if i == 0:
                    cells.append(f'<td class="family" rowspan="{len(flows)}">{e(family)}</td>')
                cells.append(f'<td class="flow-name"><a href="{link}">{e(r["flow"])}</a></td>')
                cells.append(f'<td class="state"><span class="status stage-{e(r["stage"])}">{e(STAGES.get(r["stage"], r["stage"]))}</span></td>')
                cells.append(f'<td class="state impl"><span class="status impl-{e(r["implementation"])}">{e(IMPLEMENTATION.get(r["implementation"], r["implementation"]))}</span></td>')
                cls = ' class="family-start"' if i == 0 else ""
                out.append(f"<tr{cls}>" + "".join(cells) + "</tr>")
        out.append("</tbody>")
    out += ["</table>", "</div>",
            '<p class="section-note generated">Generated from the sector metadata on every deploy. '
            f'<a href="{REPO}/blob/main/GOVERNANCE.md">Stages and implementation status</a> are defined in the governance.</p>']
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
