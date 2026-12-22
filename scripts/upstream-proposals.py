#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Carry conditions proposed here to industry-function-graph, and back.

`conditions-proposed.yaml` lists conditions a family here needs and the
upstream graph does not define yet. This script is the part of the round trip
that can be done mechanically:

  plan                 each proposed condition and where it stands:
                         new      not proposed upstream yet
                         pending  proposed upstream, not in the published graph
                         adopted  in the published graph
  plan --json          the same, for the workflow
  issue ID             title and body of the upstream proposal for one entry
  link ID URL          record the upstream proposal for one entry
  adopt                copy every adopted condition from the published graph
                       into conditions.yaml and remove it from the proposals

Options: --source PATH-OR-URL reads another copy of the published graph.

The upstream proposal is an issue on Accelerate-GmbH/industry-function-graph,
the canonical source of the graph. Its body carries the entry as a YAML block,
so an intake on that side can turn an accepted proposal into a change to
`data/conditions.csv`. Whether a concept enters the graph, and under which id,
is decided upstream; this script never edits the graph.

An entry accepted upstream under another id is not adopted automatically:
`plan` keeps reporting it as pending, and the families are switched by hand.
"""

from __future__ import annotations

import datetime
import json
import re
import sys
import textwrap
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

sys.dont_write_bytecode = True
import importlib.util

_spec = importlib.util.spec_from_file_location(
    "check_upstream_sync", Path(__file__).resolve().parent / "check-upstream-sync.py")
sync = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sync)

ROOT = Path(__file__).resolve().parent.parent
PROPOSED = ROOT / "conditions-proposed.yaml"
CONDITIONS = ROOT / "conditions.yaml"
UPSTREAM_REPO = "Accelerate-GmbH/industry-function-graph"
SOURCE_REPO = "DIDAS-swiss/Trust-Flow-Diagram-Repository"
FIELDS = ("id", "title", "kind", "broader", "definition")


def proposed() -> list[dict]:
    if not PROPOSED.exists():
        return []
    data = yaml.safe_load(PROPOSED.read_text()) or {}
    return [e for e in data.get("proposed") or [] if isinstance(e, dict) and e.get("id")]


def published(source: str) -> dict[str, dict[str, str]] | None:
    graph = sync.fetch(source)
    if graph is None:
        return None
    return sync.upstream_entries(graph, "cond", sync.CONDITION_FIELDS)


def plan(source: str) -> list[dict] | None:
    graph = published(source)
    if graph is None:
        return None
    rows = []
    for entry in proposed():
        ident = str(entry["id"])
        state = "adopted" if ident in graph else (
            "pending" if entry.get("proposed_upstream") else "new")
        rows.append({"id": ident, "state": state,
                     "proposed_upstream": entry.get("proposed_upstream") or ""})
    return rows


def issue_title(ident: str) -> str:
    return f"Propose condition: {ident}"


def issue(ident: str) -> tuple[str, str]:
    entry = next((e for e in proposed() if str(e["id"]) == ident), None)
    if entry is None:
        raise SystemExit(f"{ident}: not in {PROPOSED.name}")
    block = {k: entry[k] for k in FIELDS if entry.get(k)}
    needed = entry.get("needed_by") or []
    body = [
        f"A family in [{SOURCE_REPO}](https://github.com/{SOURCE_REPO}) needs a condition "
        f"the graph does not define. It is listed there in "
        f"[`{PROPOSED.name}`](https://github.com/{SOURCE_REPO}/blob/main/{PROPOSED.name}) "
        f"and used provisionally until the graph defines it or names the condition to use instead.",
        "",
        "## Proposed condition",
        "",
        "```yaml",
        yaml.safe_dump(block, sort_keys=False, allow_unicode=True, width=88).rstrip(),
        "```",
        "",
        "## Needed by",
        "",
    ]
    for family in needed:
        sector, _, fam = str(family).partition("/")
        body.append(f"- `{family}` ([sector](https://github.com/{SOURCE_REPO}/blob/main/{sector}/sector.yaml))")
    body += [
        "",
        "## What happens next",
        "",
        "If the graph adopts the condition under this id, the next sync removes the "
        "provisional entry downstream and the families keep the id. If it is adopted under "
        "another id, or an existing condition fits, please say which here; the families "
        "are then switched by hand.",
        "",
        "Opened by the upstream proposals workflow of the source repository.",
    ]
    return issue_title(ident), "\n".join(body)


def entry_span(text: str, ident: str) -> tuple[int, int] | None:
    """Start and end offsets of one `  - id: ident` block in a YAML list."""
    m = re.search(rf"^  - id: {re.escape(ident)}\s*$", text, re.M)
    if not m:
        return None
    nxt = re.search(r"^  - id: ", text[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(text)
    return m.start(), end


def link(ident: str, url: str) -> None:
    text = PROPOSED.read_text()
    span = entry_span(text, ident)
    if span is None:
        raise SystemExit(f"{ident}: not in {PROPOSED.name}")
    start, end = span
    block = text[start:end]
    if re.search(r"^    proposed_upstream:", block, re.M):
        block = re.sub(r"^    proposed_upstream:.*$", f"    proposed_upstream: {url}", block, flags=re.M)
    else:
        block = re.sub(r"^(    needed_by:)", f"    proposed_upstream: {url}\n\\1", block, count=1, flags=re.M)
    PROPOSED.write_text(text[:start] + block + text[end:])


def render_condition(ident: str, row: dict[str, str]) -> str:
    lines = [f"  - id: {ident}", f"    title: {row['title']}", f"    kind: {row['kind']}"]
    if row.get("broader"):
        lines.append(f"    broader: {row['broader']}")
    if row.get("substantiated_by"):
        lines.append(f"    substantiated_by: {row['substantiated_by']}")
    lines.append("    definition: >-")
    lines += textwrap.wrap(" ".join(row["definition"].split()), width=80,
                           initial_indent="      ", subsequent_indent="      ")
    return "\n".join(lines) + "\n"


def adopt(source: str) -> list[str]:
    graph = published(source)
    if graph is None:
        return []
    done = []
    conditions = CONDITIONS.read_text()
    proposals = PROPOSED.read_text()
    for entry in proposed():
        ident = str(entry["id"])
        if ident not in graph:
            continue
        if entry_span(conditions, ident) is None:
            conditions = conditions.rstrip("\n") + "\n\n" + render_condition(ident, graph[ident])
        span = entry_span(proposals, ident)
        if span:
            proposals = proposals[:span[0]] + proposals[span[1]:]
        done.append(ident)
    if done:
        today = datetime.date.today().isoformat()
        conditions = re.sub(r"^(  retrieved: ).*$", rf"\g<1>{today}", conditions, count=1, flags=re.M)
        CONDITIONS.write_text(conditions)
        PROPOSED.write_text(proposals.rstrip("\n") + "\n")
    return done


def main(argv: list[str]) -> int:
    source = sync.UPSTREAM
    if "--source" in argv:
        i = argv.index("--source")
        source = argv[i + 1]
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 1
    command, rest = argv[0], argv[1:]
    if command == "plan":
        rows = plan(source)
        if rows is None:
            return 0
        if "--json" in rest:
            print(json.dumps(rows))
        else:
            for row in rows:
                print(f"{row['state']:8} {row['id']}  {row['proposed_upstream']}")
            if not rows:
                print("No proposed conditions.")
        return 0
    if command == "issue" and len(rest) == 1:
        title, body = issue(rest[0])
        print(json.dumps({"title": title, "body": body}))
        return 0
    if command == "link" and len(rest) == 2:
        link(rest[0], rest[1])
        return 0
    if command == "adopt":
        done = adopt(source)
        print("Adopted: " + ", ".join(done) if done else "Nothing adopted.")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
