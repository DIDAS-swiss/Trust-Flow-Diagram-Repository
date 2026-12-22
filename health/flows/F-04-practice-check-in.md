---
id: F-04
title: Check-in at the practice
kind: flow
interaction_scope: multi-party
composition: atomic
data_mode: discrete
stage: draft
implementation: prototype
roadmap_step: 1
profile_status: mixed
profile_gaps:
  - GP-01
actors:
  - ch.didas.health.role.practice
  - holder
credentials:
  - betaid-sdjwt
  - urn:vct:ch.didas.health.insurance-card:1.0
protocols:
  - OpenID4VP 1.0, DCQL (swiss-profile-verification:1.0.0)
trust_markers:
  - viTM
  - caTM
  - gucaTM for the protected field
preconditions:
  - F-01
  - The patient holds a Beta-ID in the Sandbox and an insurance-card credential
produces:
  - An encounter with a verified identity and confirmed cover
---

# F-04 · Check-in at the practice

Reception obtains, from one QR code, the identity attributes it needs to open a
consultation record and the cover attributes it needs to bill for it.

## Two credentials, two issuers, one presentation

Two credentials from two unrelated issuers arrive in a single presentation. The
practice reads the identity attributes disclosed from the Confederation's
credential and the cover attributes disclosed from the insurer's, and can
compare the two. A difference between the name attested by the Confederation and
the name attested by the insurer is visible to the practice, because each value
is attested by a different party.

*Not claimed:* that both credentials are bound to the same wallet key. Key
binding is per credential — `swiss-profile-vc:1.0.0` §4.1.2 makes the `cnf`
claim conditional on the issuer enabling it — and nothing in the profiles
establishes that two credentials from different issuers share a holder key. The
profile's batch-issuance guidance points the other way, since it exists where
unlinkability across verifiers is wanted. Corroboration here rests on two
independent issuers attesting consistent values, not on a shared key.

The claim list is where the data-minimisation argument becomes concrete. The
practice asks for ten claims about cover and three about identity and for
nothing at all about health. The AHV number is among them because a Swiss
practice bills with it, which is why it is a protected field and why
the entitlement for it is written down and reviewable.

## Sequence

```mermaid
sequenceDiagram
    autonumber
    participant R as Reception (business app)
    participant GV as swiyu-verifier
    participant W as Patient wallet
    participant TR as Trust Registry

    Note over R: reviewRequest() runs per credential type.<br/>The AHV number passes only because the<br/>practice role holds that entitlement.
    R->>GV: POST /management/api/verifications<br/>(two DCQL queries in one request)
    GV-->>R: deeplink (PENDING)
    R-->>W: One QR code
    W->>GV: Fetch and verify the signed JAR
    W->>TR: Check the verifier's trust statement
    W-->>W: Holder sees both credentials and the purpose, confirms
    W->>GV: Encrypted response: Beta-ID claims + insurance card claims
    GV-->>R: SUCCESS + claims keyed by query id
    R->>R: reviewPresentation() per query
    R->>R: Cross-check: does the name on the card match the e-ID?
```

## Governance constraints

- **Protected field, explicit entitlement.** `personal_administrative_number`
  requires a Governed Use Case Authorization Trust Marker. The practice holds it;
  the pharmacy does not and `reviewRequest()` refuses a pharmacy that asks. This is
  tested: a test presents a query built for the pharmacy role and asserts that
  the AHV number is refused.
- **No health data at check-in.** The purpose scope `ch.didas.health.checkin`
  covers identity and cover. A practice that wants the patient's medication list
  is asking a different question and must register a different purpose.
- **A name mismatch is flagged to a human.** When the two issuers disagree the
  cause may be a married name, a data entry error, or a fraudulent presentation.
  Reception is better placed than software to decide which, so the flow raises
  the discrepancy rather than resolving it.
- **Retention follows the billing record**: ten years under
  OR Art. 958f for what the practice legitimately keeps, so far as the
  information forms part of a record that provision covers. The credential itself is
  not stored.

## Standardisation constraints

- **Two Credential Queries in one authorization request, as an implementation
  pattern under profile clarification.** This demonstrator places two DCQL
  Credential Queries in one authorization request, one for the Beta-ID and one
  for the insurance-card credential, each naming its own credential type and
  claim paths. OpenID4VP 1.0 defines several Credential Queries in the
  `credentials` array. `swiss-profile-verification:1.0.0` §6.1 states that
  `multiple` is NOT SUPPORTED and adds that "only a single credential can be used
  in a verification", which is not explicit about this case. The repository
  therefore treats profile conformance of this pattern as requiring
  clarification, recorded as
  [GP-01](https://github.com/Accelerate-GmbH/digital-health-swiyu-vaccination/blob/main/docs/swiss-profile-gaps.md#gp-01--multi-credential-and-multi-instance-presentation-semantics).
- `accepted_issuer_dids` is set per query, so the Beta-ID must come from the
  Beta Credential Service and the card from the patient's insurer. Without it the
  verifier would accept any issuer, which `checkVerificationRequest()` refuses.
- Beta-ID carries a subset of the EID content of Art. 15 para. 1 BGEID - surname,
  given names, date of birth, AHV number - plus the derived `age_over_18`. This
  flow uses only claims in that subset. This demonstrator currently uses the
  Beta-ID; migration to the production e-ID will require the final production
  issuer, `vct` and schema or profile details once those are available, and the
  production credential is not assumed to be a drop-in replacement.
- The insurance card models FHIR `Coverage`; there is no openEHR archetype for
  an insurance relationship and inventing one would be worse than pointing at
  the standard that already covers it.

## Open questions

1. **Patients without a wallet.** Check-in must degrade to the plastic card
   without making those patients second-class. This is a service-design question
   the demo does not answer.
2. **Delegation.** A parent checking in a child, or a carer acting for someone
   else, has no representation model in the trust infrastructure today.
3. **Whether the practice should receive a name at all** when the appointment
   already establishes it. Asking for less than the entitlement permits remains
   allowed and arguably should be the default.

## Implementation status

`implemented`. `PraxisService.startCheckIn` / `completeCheckIn`; covered by
`apps/demo/test/journey.test.ts`, including the declined-confirmation and
missing-credential paths.
