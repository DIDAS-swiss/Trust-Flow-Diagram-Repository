# How flows are classified

This repository already sorts flows by sector: `banking/`, `education/`, and
`basic-flow/` for the reference model. That convention works and is kept. What
follows writes it down, gives the sector names a source outside this repository,
and adds a small metadata file per sector so the classification can be read by
something other than a person looking at a directory listing.

Nothing moves. No existing flow is renamed.

## The two levels

```
<sector>/                        e.g. banking/, education/, health/
  <use-case-family>/             e.g. KYC Credential/
    <flow>.svg | <flow>.likec4   the diagram itself
    README.md
```

**Sector** is the industry the relying party operates in. **Use case family**
groups flows that share a trigger and a set of actors. KYC onboarding and re-KYC
belong together. Issuing a school certificate and matriculating at a university
do not.

A sector with one family may keep its flows directly under the sector
directory, as `education/` does today. The second level is there when it earns
its place.

## Sector names come from NOGA

Sector names are taken from [NOGA
2025](https://www.kubb-tool.bfs.admin.ch/en), the Federal Statistical Office's
General Classification of Economic Activities. NOGA is the Swiss
implementation of the European NACE Rev. 2.1, which derives from the UN's ISIC
Rev. 5, so a sector named here is a sector a Swiss authority, an EU body and a
UN statistical office all recognise.

"Derives from" understates it at the levels this repository uses. The section
letters and division numbers are *identical* to ISIC Rev. 5 — checked against
the UN Statistics Division's published structure file, all 22 sections and all
23 divisions codified here agree, with three section titles differing in
spelling only. `noga-2025.yaml` records that as `equivalent_to`. It stops at
division level, where NACE and NOGA add detail ISIC does not have, which is
another reason to key on the division.

The reason to anchor to a published classification is narrow and practical.
"Banking", "finance", "fintech" and "financial services" are four names for one
sector. A repository that accumulates flows from many contributors will
acquire all four unless the naming has a source. NOGA is that source, it is free
and the Federal Statistical Office maintains it.

**Key on the division number, not the section letter.** The letters are not
stable across revisions. Between NACE Rev. 2 and NOGA 2025, finance moved from K
to L, education from P to Q and human health from Q to R. The division numbers,
64, 85 and 86, did not move. A classification keyed on letters would have been
wrong within a year of being written.

| Directory | NOGA 2025 division | Section |
| --- | --- | --- |
| `banking/` | 64, Financial service activities, except insurance and pension funding | L, Financial and insurance activities |
| `education/` | 85, Education | Q, Education |
| `health/` | 86, Human health activities | R, Human health and social work activities |
| `retail/` | 47, Retail trade | G, Wholesale and retail trade |
| `accommodation/` | 55, Accommodation | I, Accommodation and food service activities |
| `food-and-beverage/` | 56, Food and beverage service activities | I, Accommodation and food service activities |
| `telecommunications/` | 61, Telecommunication | K, Telecommunication, computer programming, consulting, computing infrastructure and other information service activities |
| `basic-flow/` | none, because it is the reference model rather than a sector | n/a |

A directory name stays short and readable. `health/`, not `human-health-activities/`.
The NOGA code lives in the metadata below, where precision belongs.

## The codified entries

[`noga-2025.yaml`](noga-2025.yaml) holds the classification itself, so that
classifying a sector is a choice from a list rather than a transcription from a
website.

| Part of the file | What is in it |
| --- | --- |
| `scheme` | Which classification this is, who publishes it, where to look a code up and when the entries were read |
| `sections` | All 22 section letters with their titles, complete |
| `divisions` | The divisions this repository uses, plus the ones a trust flow is most likely to need, each with its section and, where the choice between two divisions is easy to get wrong, a note |

Search it from the command line:

```bash
python3 scripts/check-classification.py --noga            # everything
python3 scripts/check-classification.py --noga insurance  # by title
python3 scripts/check-classification.py --noga 86         # by code
```

A search that matches one division prints the block ready to paste:

```
$ python3 scripts/check-classification.py --noga 86
NOGA 2025 divisions codified here
------------------------------------------------------------------------
  86  Human health activities   (section R)   [claimed by health/]

Paste this into <your-sector>/sector.yaml:

noga:
  division: "86"
  division_title: Human health activities
  section: R
  section_title: Human health and social work activities
  scheme: NOGA 2025
```

The section list is complete, so the check treats a section letter outside it
as an error. The division list is a working subset: transcribing all 87
divisions would add rows that no trust flow will claim, each carrying a title
that has to be right. A division that is in the file is checked against it. A
division that is missing is accepted and the check asks for the row to be added
in the same pull request, which is how the file grows.

Every row was read from the KUBB page for that code,
`https://www.kubb-tool.bfs.admin.ch/en/noga/2025/<code>`. Titles are recorded in
sentence case. KUBB prints section titles in capitals, which is a rendering
choice rather than part of the name.

## The second axis: business function

A sector says which industry the relying party is in. It does not say what kind
of work the flow is. Re-KYC, university matriculation and patient admission sit
in three different sectors, and two of them are the same work — establishing
that a person is who they claim before a relationship starts or resumes.

Sector alone cannot express that, so a reader looking for "how is identity
proofing done here" has to open every sector and guess. Each family therefore
also names a **function**:

```yaml
    functions:
      primary: relationship-onboarding
      supporting: [identity-proofing, regulatory-compliance]
```

One primary — the thing the family exists to do — and any number of supporting.
The ids come from [`functions.yaml`](functions.yaml), searchable the same way
the divisions are:

```bash
python3 scripts/check-classification.py --functions onboarding
```

Functions are deliberately **not** exclusive. Two sectors performing the same
function is the entire point of the axis, so unlike a division, a function is
not claimed by one directory. Nor are they derived from the sector: "quality
audit" is the same function in automotive and in pharma, and it stays the same
function here.

The list is also deliberately wider than the flows this repository holds today.
A verifiable credential carries any signed, structured, machine-checkable claim,
and identity is the most familiar payload rather than the only valuable one — a
test certificate, a customs declaration, a conformity statement, an emissions
figure, a consent record and an invoice are all structured assertions worth
checking without ringing the issuer. Most of the 28 functions have no flow here
yet, which is the point: the axis should not need widening every time the
repository grows sideways.

Two rules keep it from sprawling. A function is **work, not a credential type** —
"diploma" is a credential, "certification and attestation" is the function that
issues one. And a function is **sector-independent** — if it cannot be stated
without naming an industry, it belongs in a flow instead.

The vocabulary is maintained in
[industry-function-graph](https://github.com/DIDAS-swiss/industry-function-graph),
which keys its functions to the same division numbers used here and links its
use cases back to the flows in this repository. `functions.yaml` is a local copy
for the same reason `noga-2025.yaml` is: classifying should be a choice from a
list, and the check has to work offline.

**A family whose flows have different primary functions is a family worth
splitting.** `education/` is the current example: the school issues a
certificate and the university onboards a student, which are two kinds of work
in one family. The `functions` block records the dominant one and says so in a
comment rather than quietly picking a side.

Where a family is heterogeneous enough that no dominant function is defensible,
it declares none. `health/immunization` is the current example: ten flows
spanning actor onboarding, issuance, presentation, check-in, redemption,
lifecycle correction, a local projection, IPS composition, secondary research
use and continuous measurement. Picking one would be classifying a narrative
rather than the work.

Three things are distinct and a directory does not settle any of them:

| | |
| --- | --- |
| **Repository navigation family** | The directory a reader browses. It groups flows that belong together in a story |
| **Canonical use case** | One reusable unit of work, which is what carries one primary business function |
| **Primary business function** | The kind of work, from `functions.yaml` |

A large narrative family is not automatically a canonical use case, and the
current directory structure does not decide the semantic classification. Where
the two disagree, leave the function unset rather than force the family to be
something it is not.

**A missing catalogue entry is not solved by approximation.** `health/public-health-statistics`
declares no function because the catalogue has no official-statistics or
population-analytics entry, and the nearest one, `research-and-development`,
would erase the distinction between a statistical mandate and the Human
Research Act that the health model exists to preserve. If that is a reusable
cross-sector function it belongs upstream first, and is then synchronised.

### Adoption is gradual

A family without a `functions` block is a note, not a failure — the same
treatment an uncodified division gets. A family naming a function that does not
exist **is** a failure, because that is a typo or an invention and both spread.

## Composability: value streams and conditions

Sector and function say where a family belongs. They do not say where it sits in
an end-to-end sequence, or what has to be true before it can run — and that is
what lets one family plug into another.

**Value stream**, optional, one per family. Where the work sits end to end:

```yaml
    value_stream: order-to-cash
```

The concept follows [ArchiMate's Value Stream
element](https://pubs.opengroup.org/architecture/archimate32-doc/) — a sequence
of activities creating an overall result. There is no openly licensed catalogue
of value streams, so [`value-streams.yaml`](value-streams.yaml) is ours, synced
from [industry-function-graph](https://github.com/DIDAS-swiss/industry-function-graph)
and marked provisional. Search it with `--streams <query>`.

**Conditions**, the interface. What a family needs, and what it leaves behind:

```yaml
    conditions:
      requires: [identity-evidence-available]
      provides: [kyc-attestation-held, customer-relationship-open]
```

Ids come from [`conditions.yaml`](conditions.yaml), searchable with
`--conditions <query>`. Each carries a **kind** — `evidence` is what a party can
show, `fact` is what has been established about them, `relationship` is a
standing tie between two parties, and `outcome` is the result a use case exists
to produce.

Each also carries **`broader`**, which places it in a lattice, and the lattice
is what makes the derivation work. Upstream's rule:

> A provision satisfies a requirement when the provided condition is the
> required one **or narrower**.

So `basic-flow/` provides `eid-held`, banking requires
`identity-evidence-available`, `eid-held` is narrower than it, and the two
compose without either family naming the other. A second identity credential
placed under the same broad condition composes with banking on the day it is
added, and no `sector.yaml` changes.

That is also why banking and education require the broad condition rather than
`eid-held`. Upstream states the rule on its own `identity-verification` row: any
identity credential meeting the assurance the interaction needs will do, and the
flow names which one. Requiring `eid-held` would pin the interface to one
credential and make every other one a change to this file.

The check then **derives** the composition — nobody draws these arrows:

```
basic-flow/trust-infrastructure
    -> banking/kyc-credential                        via identity-evidence-available
    -> education/certificates-and-enrolment          via identity-evidence-available
banking/kyc-credential
    -> banking/re-identification-forgotten-password  via customer-relationship-open
    -> banking/re-identification-age-of-majority     via customer-relationship-open
```

`basic-flow/` requires nothing and provides `eid-held`, which is why it comes
out as the root of the graph rather than being declared one.

Two more things fall out of the same data. A condition some family requires that
no family provides, and that nothing narrower reaches, is a **flow this
repository has not written down yet**, and the check names them. Two families
with the same requires and provides are probably **one family**, and it says
that too.

Conditions are deliberately coarse — `secondary-education-credential-held`, not
`gymnasiale-maturitaet-2026-held`. An interface with one implementor is not an
interface, and the point is that flows nobody has written yet plug into the same
sockets as the ecosystem iterates.

### Keeping the copies honest

All three catalogues are copies of an upstream vocabulary:

| File | Where it comes from |
| --- | --- |
| `functions.yaml` | Synchronised from [industry-function-graph](https://github.com/DIDAS-swiss/industry-function-graph) |
| `value-streams.yaml` | Synchronised from industry-function-graph, including the function each stage names |
| `conditions.yaml` | Synchronised from industry-function-graph, including each condition's kind and its place in the lattice |

`conditions.yaml` was `states.yaml`, and it was the exception: upstream
published no interface vocabulary, so the local one was this repository's own
and nothing compared it. Upstream now publishes a typed condition scheme, so the
exception is gone and the file is checked like the other two.

Copies drift, and nothing in the classification check would notice: it compares
`sector.yaml` files against the local copies, which is exactly how two
repositories end up quietly disagreeing about what `identity-proofing` means.

`scripts/check-upstream-sync.py` reads the published graph and compares all
three files against it, field by field: the id, the title, the definition and
the broader concept, plus a condition's kind and the credential type upstream
links it to. Comparing ids and titles alone is not enough, and this repository
has the scar to prove it — a renamed function had its id and title updated by
hand while its definition stayed behind, and the check passed. A condition's
kind is compared for the same reason it is checked locally: the lattice refuses
an edge between two kinds, so a kind edited here and not upstream would change
what composes.

It runs on pull requests that touch those files and, more usefully, **weekly**,
because drift normally arrives from a change upstream, which is a change no pull
request here touches.

Being unable to reach the upstream graph is reported and passed. That is not a
contributor's fault. Disagreeing with it is a failure.

To change a shared vocabulary: change it upstream first, then sync the copy
here in a pull request that says so.

### Conditions that upstream does not have yet

A new flow can need a condition the upstream graph does not define. It does not
wait for the graph: the condition goes into `conditions-proposed.yaml`, with
the same fields as `conditions.yaml`, a link to the proposal made upstream in
`proposed_upstream`, and the families that use it in `needed_by`. A family may
then require or provide it, and the classification check reports this as a
note with the link rather than as an error. `check-upstream-sync.py` compares
only `conditions.yaml`, so a proposed entry does not count as drift.

The round trip is automated by the *upstream proposals* workflow and
`scripts/upstream-proposals.py`, and every change it makes arrives here as a
pull request:

1. An entry without `proposed_upstream` is proposed after the merge: the
   workflow opens an issue on
   [Accelerate-GmbH/industry-function-graph](https://github.com/Accelerate-GmbH/industry-function-graph),
   the canonical source of the graph, with the entry as a YAML block and the
   families that need it, and opens a pull request here that records the link.
   It needs the secret `UPSTREAM_PROPOSALS_TOKEN`; without it, it reports what
   it would propose.
2. Once the published graph defines the condition, the workflow copies the
   upstream definition into `conditions.yaml`, removes the proposed entry and
   opens a pull request. The families keep the same id.
3. If upstream adopts the concept under another id, or points to an existing
   condition, the entry stays pending and the families are switched by hand.

`python3 scripts/upstream-proposals.py plan` shows where each proposed
condition stands.

### What is deliberately not here

`industry-function-graph` also records value drivers, transformation modes,
trust roles and what evidence a credential replaces. Those are an analytical
layer for reasoning about where credentials pay off. They are not asked for
here, because this repository classifies diagrams and a contributor adding a
flow should not have to fill in a research instrument. Sector, function, stream
and conditions are the minimum that makes a flow findable and composable.

Two words now carry more than one meaning across the two repositories, and
neither is a synonym for the other.

**Transformation.** Upstream's `TransformationMode` says how much a process
changes when verifiable data enters it: digitise, optimise, redesign, enable.
The `kind: transformation` a health flow carries says something else entirely —
that the flow is a local data transformation rather than an exchange between
parties, which is what F-07 is when it projects a released claim set into FHIR
and openEHR. A flow can be a transformation in the local sense and a digitise
in upstream's.

**Kind.** A condition's `kind` is one of the four upstream types. A health
flow's `kind` is `flow` or `transformation`. The health flow axes are defined in
[digital-health_swiyu](https://github.com/DIDAS-swiss/digital-health_swiyu),
which is where the health flows are written, and changing either name is a
change to both repositories rather than to this file.

Upstream also models **use case patterns** and the **flows** that realise them,
which is the same separation from the other end: a pattern is the reusable unit
of business activity, and a flow is one ecosystem's implementation of it. This
repository holds the flows. Registering them against the patterns they realise
is upstream work, and `healthcare-admission-ch` is the entry that has no
`documented_by` link back here.

## `sector.yaml`

One file per sector directory, so the classification is machine-readable and
the portal can eventually be generated from it instead of hand-maintained.

```yaml
# health/sector.yaml
sector: health
title: Health
noga:
  division: "86"
  division_title: Human health activities
  section: R
  section_title: Human health and social work activities
  scheme: NOGA 2025
families:
  - id: immunization
    title: Immunization and vaccination records
    functions:
      primary: service-delivery
      supporting: [identity-proofing, records-management]
    flows:
      - id: F-01
        title: Becoming an actor in the health trust domain
```

| Field | Meaning |
| --- | --- |
| `sector` | Directory name |
| `title` | What the portal shows |
| `noga` | The classification entry, with the scheme version that was read |
| `families[]` | Use-case families, each with its flows |
| `functions` | What kind of work the family is: one `primary`, any number of `supporting` |
| `stage`, `implementation` | Per flow: how far the document and an implementation have got. See below |

Kept deliberately small. A schema nobody fills in is worse than a convention
nobody wrote down.

## Adding a flow

Most contributions add a flow to a sector that already exists. That is four
questions and one file. The pull request template asks for the answers, so the
classification is settled while the flow is fresh rather than chased in review.

If you would rather pick than type, open a **Propose a new flow** issue. Its
dropdowns are generated from `noga-2025.yaml`, `functions.yaml` and the
`sector.yaml` files, so they cannot offer an option the check will reject — and
the check fails if the form drifts from the catalogues. GitHub renders dropdowns
in issue forms but not in pull request templates, which is why the pickable
version lives there.

1. **Which sector?** The industry the *relying party* operates in, not the
   industry of whoever wrote the flow. A bank verifying a school certificate is
   a banking flow.
2. **Which family?** Does it share a trigger and a set of actors with a family
   that is already there? If yes, add it to that family's `flows:` list. If no,
   add a family. A family is cheap. Getting one wrong is not.
3. **What kind of work is it?** If the flow starts a new family, give the family
   a `functions` block — `--functions <search>` prints one ready to paste. If it
   joins an existing family and does something materially different, that is a
   sign it is a new family.
4. **How far has it got?** A new flow is `stage: draft`. Its `implementation`
   is `none` unless there is a design, prototype, pilot or production system to
   link. See below.

Then add these lines to `<sector>/sector.yaml` and run the check:

```yaml
      - id: F-12
        title: What this flow shows
        stage: draft
        implementation: none
        diagram: diagrams/F-12-example.png   # optional
```

```bash
python3 scripts/check-classification.py
```

## Adding a sector

1. Find the **division** with
   `python3 scripts/check-classification.py --noga <search>`. If nothing
   matches, look the activity up in [KUBB](https://www.kubb-tool.bfs.admin.ch/en),
   take the division and add its row to
   [`noga-2025.yaml`](noga-2025.yaml) in the same pull request.
2. Create `<sector>/` and let the script write the file:

   ```bash
   python3 scripts/check-classification.py --new retail 47
   ```

   That writes `retail/sector.yaml` with the whole `noga:` block filled in from
   the codified entry, and a family stub waiting for its functions. Without the
   division it writes the stub and tells you which two searches to run. Copying
   [`sector.template.yaml`](sector.template.yaml) by hand does the same job.
3. Fill in the family's **functions** with
   `python3 scripts/check-classification.py --functions <search>`.
4. Add a `README.md` naming the flows and their contributors, as `banking/` and
   `education/` do.
5. Add a card to the portal in `index.html`, with the division beside the sector
   name as the existing cards have.
6. Run `python3 scripts/check-classification.py`.

If two contributors reach for the same sector under different names, the
division number settles it: one division, one directory. The check enforces
that.

## Stage and implementation

Each flow carries two fields, decided in [GOVERNANCE.md](GOVERNANCE.md) (D1 to
D4). Families carry neither; they are read from their flows.

| Field | Values | Says |
| --- | --- | --- |
| `stage` | `draft`, `reviewed`, `reference`, `deprecated` | How far the flow document has got, and who approved it |
| `implementation` | `none`, `design`, `prototype`, `pilot`, `production` | How far an implementation has got, with a link as evidence |

The criteria and approver for each stage are in
[GOVERNANCE.md](GOVERNANCE.md#document-stages). A stage changes in a pull
request of its own. The implementation values are the evidence status of the
use-case repository, so the same word means the same thing in both.

## What the check enforces

[`scripts/check-classification.py`](scripts/check-classification.py) runs in CI
on every pull request that touches a sector. It runs locally in under a second.
It fails on:

- a sector directory with no `sector.yaml`
- a missing or malformed NOGA entry, unless the sector is the reference model
- a `division` that is not a quoted string of digits, because `"08"` and `8` are
  different divisions
- a `section` letter that is not one of the 22 in [`noga-2025.yaml`](noga-2025.yaml)
- a `section_title` or `division_title` that differs from the codified title
- a division that sits in a different section from the one the sector claims
- a malformed row in `noga-2025.yaml` itself: a division that is not two digits,
  listed twice, untitled, or filed under a section letter that does not exist
- two sectors claiming the same division
- a flow without `stage` or `implementation`, a value outside those vocabularies, or a family that still carries `status`
- a duplicate flow id inside one sector
- a `functions` block that is malformed, has no `primary`, names a function that
  is not in [`functions.yaml`](functions.yaml), or lists the same function as
  both primary and supporting
- a malformed row in `functions.yaml` itself: a function with no title, no
  definition, or a `broader` that is not in the list
- a `directory:` or `diagram:` that points at a file that is not there
- a `value_stream` that is not in `value-streams.yaml`
- a malformed `conditions` block, one that provides nothing, one naming a
  condition that is not in `conditions.yaml`, or one still using the former
  names `states` and `establishes`
- a malformed row in `conditions.yaml` itself: a condition with no definition, a
  `kind` outside the four upstream types, a `broader` that is not in the
  catalogue, a `broader` edge between two kinds, or a cycle
- an issue form whose dropdowns no longer match the catalogues, because a
  dropdown's options are fixed when the file is written and nothing else would
  catch the drift

It notes, without failing, a division that is not yet codified, a family with no
`functions` block yet, and a `scheme` that names a classification other than the
codified one. All three are things a reviewer should see and none is a reason to
block a pull request.

It prints a table of sectors, divisions, families and flow counts, plus how many
families carry a function, so running it is also the quickest way to see what the
repository currently holds and how far the second axis has got.

## How the portal shows it

Each card in `index.html` carries its sector name and its NOGA division. The
division is the part that travels: it means the same thing in a Swiss register,
an EU register and a UN statistical office, whereas the label above it is chosen
for readability.

The cards are still written by hand. The intended next step is to generate that
section of `index.html` from the `sector.yaml` files, so adding a flow is one
YAML edit and the site follows. The metadata is already shaped for it: every
field the cards display is present. Doing it now would mean rewriting a page
that three open pull requests touch, so it is left as the obvious follow-up
rather than folded in here.

## What this does not classify

Flows are also distinguished by **trust role**, meaning who issues, who verifies
and who holds. They are distinguished again by the **protocols** they exercise.
Neither axis is captured here.
Sector and use case family answer "where does this belong in the repository",
which is the question a contributor asks first and a reader asks second. A second
axis can be added when there are enough flows for it to pay for itself.
