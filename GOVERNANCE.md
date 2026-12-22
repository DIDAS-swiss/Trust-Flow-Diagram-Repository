# Governance

> **Proposal, not in force.** This document sets out the decisions this
> repository needs on lifecycle stages, roles and review. Each open decision is
> marked **Decision D*n*** with a recommendation. Until they are taken, the
> status vocabulary in [CLASSIFICATION.md](CLASSIFICATION.md#status-vocabulary)
> applies unchanged.

## Why a decision is needed

One `status` field answers two different questions today:

1. **How far has the flow document got?** Is it a transcription of a workshop
   board, a reviewed description, or a reference that others may build on?
2. **How far has an implementation got?** Is there nothing yet, a demo, a pilot,
   or a system in production?

The values mix both. `draft` and `specified` describe the document; `roadmap`,
`partial` and `implemented` describe code; `in-progress` and `stable` could mean
either. Families have a second vocabulary of their own. On 22 December 2026 the
eleven health flows read as *Implemented* while their documents were drafts,
which is how the mix shows up to a reader.

Nothing in the repository says who may move a flow from one value to another,
or on what evidence. The status is set by whoever writes the pull request.

| Value | Used by | What it says today |
| --- | --- | --- |
| `draft` | 20 flows, 8 families | The document is unreviewed |
| `specified` | 7 flows | The document is written out; reviewed by nobody in particular |
| `roadmap` | none since 22 December 2026 | Planned, not built |
| `partial` | none since 22 December 2026 | Built in part |
| `implemented` | none since 22 December 2026 | Built, in the health demo |
| `in-progress` | 4 families | Either of the above |
| `stable` | 1 family (`basic-flow`) | Not defined |

Ten flows, in banking, education and the basic flow, carry no status and show
their family's.

## Proposal

### Two fields instead of one

**Decision D1: separate the document stage from the implementation status.**
Recommended. Every flow carries `stage` (how far the document has got) and
`implementation` (how far an implementation has got). The homepage shows both.

The implementation status reuses the *evidence status* of the
[use-case repository](https://github.com/DIDAS-swiss/use-case-repository/blob/main/GOVERNANCE.md#evidence-status-and-editorial-reviews),
so the same word means the same thing in both places.

### Document stages

**Decision D2: the stages and their criteria.** Recommended:

| Stage | Meaning | Criteria to reach it | Who approves |
| --- | --- | --- | --- |
| `draft` | Written down, not reviewed. Includes transcriptions of workshop boards and proposals | Classified (sector, family, function, conditions); source given; marked as draft on the page | Any maintainer, on merge |
| `reviewed` | Checked against its sources by someone other than the author | Every protocol statement cites the swiyu specification at a pinned commit; every legal statement cites Fedlex with the date read; each statement marked as law, swiyu specification, DIDAS proposal or editorial; open points listed; one review by a person other than the author | Flow reviewer (see *Roles*) |
| `reference` | Endorsed for reuse: others may build on it and cite it | `reviewed`; no open point that changes the flow's outcome; accepted by the domain steward for its sector, or the initiative leads where none is named | Domain steward, or initiative leads |
| `deprecated` | Kept for traceability, no longer recommended | Reason and successor, if any, recorded in the flow | Domain steward, or initiative leads |

A flow moves one stage at a time, in a pull request that changes only the stage,
states which criteria are met and links the evidence. A change of the law or of
the swiyu specification that a `reviewed` or `reference` flow relies on returns
it to `draft` until it is checked again.

The tobacco flows illustrate the stages: they are `draft` because they are
transcribed from consultation boards and were checked against the specification
and the law by their author only. A second reviewer would make them `reviewed`.
They could not become `reference` while their open points include the missing
industry trust framework.

### Implementation status

**Decision D3: the implementation values.** Recommended, from the use-case
repository's evidence status:

| Value | Meaning | Evidence |
| --- | --- | --- |
| `none` | Nothing built | None |
| `design` | A technical design exists | Link to the design |
| `prototype` | Runs in a demo or test environment | Link to the code or demo, and what it covers |
| `pilot` | Runs with real participants in a limited setting | Public reference to the pilot |
| `production` | In operational use | Public reference |

`partial` is not a value: a prototype that covers part of the flow is a
`prototype`, and the flow says which part. The implementation status needs no
approver beyond the merge; it needs the link.

### Families

**Decision D4: families carry no status of their own.** Recommended. A family is
a grouping; its stage is read from its flows. The homepage shows the flows. If a
family status is kept, it should be derived by the check (for example, the
lowest stage among its flows) rather than set by hand.

### Mapping today's values

**Decision D5: how today's values move to the new fields.** Recommended, applied
in one pull request after D1 to D4 are decided:

| Today | `stage` | `implementation` |
| --- | --- | --- |
| `draft` | `draft` | `none`, unless the flow names an implementation |
| `specified` | `draft` (no review is recorded) | `none` |
| Health flows (were `implemented`, `partial`, `roadmap`) | `draft` | `prototype` for F-01 to F-07, with the demo link each flow already gives; `none` for F-08 to F-11 |
| Flows with no status | `draft` | `none` |
| `basic-flow` family (`stable`) | `draft` for its flows until reviewed | `none` |

Moving `specified` back to `draft` is deliberate: nothing records that these
flows were reviewed by anyone but their author.

## Roles

**Decision D6: the roles and who holds them.** Recommended, aligned with the
use-case repository:

| Role | In this repository |
| --- | --- |
| **Contributor** | Anyone who opens a pull request. Writes and updates flows |
| **Maintainer** | Merges pull requests, keeps the checks and workflows working. Approves `draft` |
| **Flow reviewer** | Reviews a flow against its sources and approves `reviewed`. Not the author of the flow under review. Listed in a `REVIEWERS.md` |
| **Domain steward** | Approves `reference` and `deprecated` for a sector. Shared with the use-case repository's [STEWARDS.md](https://github.com/DIDAS-swiss/use-case-repository/blob/main/STEWARDS.md), so a sector has one steward across both repositories |
| **Initiative leads** | Act as domain steward where none is named, and decide escalations |

Who holds each role is not proposed here: **D6** names the people or teams.

**Decision D7: the review rule.** Recommended: a change to a flow's stage, or to
governance metadata, needs one approving review by someone other than the
author; editorial corrections and new drafts can be merged by a maintainer.
Enforced with branch protection on `main` and a `CODEOWNERS` file once the roles
are filled.

## Upstream vocabularies

Functions, value streams and conditions are synced from
[industry-function-graph](https://github.com/DIDAS-swiss/industry-function-graph),
whose source is Accelerate-GmbH/industry-function-graph. Decisions about those
vocabularies are taken there; this repository proposes and adopts (see
[CLASSIFICATION.md](CLASSIFICATION.md#conditions-that-upstream-does-not-have-yet)).

**Decision D8: who may accept automated proposals upstream.** To be agreed with
Accelerate: whether issues opened by this repository's workflow are welcome, who
triages them, and the token that opens them.

## Decisions at a glance

| | Decision | Recommendation |
| --- | --- | --- |
| D1 | Separate document stage and implementation status | Yes |
| D2 | Stages `draft`, `reviewed`, `reference`, `deprecated`, with the criteria above | Yes |
| D3 | Implementation values from the use-case repository's evidence status | Yes |
| D4 | No hand-set family status | Yes, or derive it |
| D5 | Mapping of today's values | As in the table |
| D6 | Roles, and who holds them | Roles as above; holders to be named |
| D7 | One review by a non-author for stage and governance changes | Yes |
| D8 | Automated proposals to the upstream graph | Agree with Accelerate |
