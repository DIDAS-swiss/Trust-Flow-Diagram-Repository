# Instructions for automated contributors

This file is for tools and automated workflows that write to this repository.
People follow the same rules through the [README](README.md),
[CLASSIFICATION.md](CLASSIFICATION.md) and the pull request template.

## Read first

- [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md): language and editorial rules for
  all text, common to the DIDAS repositories.
- [CLASSIFICATION.md](CLASSIFICATION.md): sectors, families, functions and the
  conditions that define how flows compose.

## Rules

1. Apply EDITORIAL_POLICY.md to every contribution: flows, diagrams, generated
   text, commit messages, issues, pull requests and comments. Review the text
   against section 13 of the policy before submitting it.
2. Do not refer to the tool or model that produced a contribution in its text
   (policy, section 12).
3. Keep corrections of wording and changes of technical, semantic, legal or
   normative meaning in separate pull requests (policy, section 14).
4. Keep identifiers, names, quotations and machine-readable values as they are:
   flow and family ids, state ids, NOGA codes, claim names and the option
   values of the issue form.
5. Do not present a proposal as a DIDAS position (policy, section 12). Mark the
   source of each statement in a flow: Swiss law, swiyu specification, DIDAS
   proposal or editorial.
6. Check every statement about swiyu against the published specification
   (swiyu-admin-ch) and cite it with a pinned commit. Check every legal
   statement against Fedlex and give the date it was read.
7. Do not merge or approve pull requests, and do not change workflows or
   governance metadata as a side effect of another change.

## Checks before a pull request

```sh
python3 scripts/check-classification.py
python3 scripts/editorial_check.py --changed origin/main
```

After a change to a `sector.yaml`, `conditions.yaml`, `conditions-proposed.yaml`, `functions.yaml` or
`noga-2025.yaml`, regenerate the issue form with
`python3 scripts/check-classification.py --issue-form`.
