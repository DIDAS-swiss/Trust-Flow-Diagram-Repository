---
id: tobacco-pos-b-private-age-credential-at-the-till
title: "Point of sale B: private age credential at the till"
kind: flow
interaction_scope: multi-party
composition: atomic
data_mode: discrete
stage: draft
implementation: none
requested_claims: "age_over_18 (and the photo, if the industry standard requires it)"
credentials:
  - "Private age credential (industry standard: age_over_18, name; several issuers)"
protocols:
  - OpenID4VP 1.0 (swiss-profile-verification)
  - OpenID4VCI 1.0 (swiss-profile-issuance)
produces:
  - restricted-sale-permitted
use_cases:
  - https://github.com/DIDAS-swiss/use-case-repository/issues/3
source:
  board: "Age Verification Tobacco - Point of Sale"
  url: https://miro.com/app/board/uXjVEIFb1BY=/?moveToWidget=3458764693362544659
  read: 2026-12-22
---

# Point of sale B: private age credential at the till

A swiyu credential with `age_over_18` and the name, issued once after a live check and shown at the till. This is the path without the e-ID.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Point of Sale](https://miro.com/app/board/uXjVEIFb1BY=/?moveToWidget=3458764693362544659) on 2026-12-22. Use case: [#3 Check age at a tobacco checkout](https://github.com/DIDAS-swiss/use-case-repository/issues/3).

> **Requires a new industry-standard trust framework.** This flow does not rest on the e-ID and its legal basis. It depends on a trust framework for private age credentials that does not exist yet, with three parts:
>
> - **Organisational:** a body that governs the framework and approves and audits issuers and onboarding providers.
> - **Technical:** a protected credential type in the swiyu trust infrastructure, with a piTLS for the type and a piaTS per authorised issuer.
> - **Semantic:** a common credential profile (schema and claim names, at least `age_over_18` and the name) that every issuer follows.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| Private age credential (industry standard: age_over_18, name; several issuers) | age_over_18 (and the photo, if the industry standard requires it) | Point of sale (till, staff) |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Customer (swiyu or certified wallet)
    participant I as Issuer (customer service, third party or online portal)
    participant P as Point of sale (till, staff)
    participant T as Trust infrastructure (FOITT registries)

    I->>T: 1 Issuer registered, DID and status list published
    W->>I: 2 Apply at a customer service desk or online
    I->>I: 3 Live onboarding: e-ID, ID chip via NFC or an onboarding provider, no upload of an ID copy
    I->>W: 4 Credential with holder binding, as a batch: age_over_18 and name, time-limited
    I->>I: 5 Keep only date, result and method, no issued copies and no keys
    P->>W: 6 Ask for age_over_18 (and the photo, if the industry standard requires it)
    W->>P: 7 Show who is checking, send a fresh copy with key binding
    P->>P: 8 Check signature, key binding and status, staff compare the photo by eye
    P->>T: 9 Load the whole status list
    P->>P: 10 Keep only time, result and method
    P->>W: Sale
```

## Governance named on the board

- Industry standard: one credential with a common profile (age_over_18, name), several issuers
- Authorised issuers: protected credential type, piTLS for the type and a piaTS per issuer (Trust Protocol 2.0, to be confirmed)
- Issuers must not keep issued copies or key pairs (unlinkability)
- Photo at the till: required or optional? (open)

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
| Only authorised issuers for the private age credential | Mechanism specified: a credential type is protected if its `vct` is on the active piTLS, and its issuers need a piaTS. Today both statements come from the one trust statement issuer of the trust registry. The boards mark this as to be confirmed. | [Trust Protocol 2.0, protected issuance](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L67-L73), [Swiss Profile Trust](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-trust.md#L65) |
| Batch issuance, one key pair per copy | Specified. Batch issuance is recommended for privacy-relevant use cases, with at least 10 credentials per batch. The profile states that no wallet is guaranteed to use each copy only once, and that issuers and verifiers should not rely on it. | [Swiss Profile Issuance §12.2.4, §14.6, §14.A](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-issuance.md#L195-L197) |
| Wallet shows the verified name and the published request | Specified. The verifier **MUST** provide its Identity Trust Statement and the Verification Query Public Statement for the request, which states the purpose and the request publicly. | [Trust Protocol 2.0](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L174-L175), [vqPS](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L864-L870) |
| Copy bound to this verifier | Specified. The Key Binding JWT `aud` **MUST** be the `client_id` from the verifier's request. | [Swiss Profile VC §4.3](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-vc.md#L197-L199) |
| Status list loaded as a whole, cached | The swiyu verifier software fetches the whole status list. Its cache time defaults to 0; a cache for offline use is a deployment choice, and its maximum age is open on the boards. | [swiyu-verifier StatusListResolver](https://github.com/swiyu-admin-ch/swiyu-verifier/blob/0bf4cdc149ef7e0651c1ee82b1f5b2ce35518496/verifier-service/src/main/java/ch/admin/bj/swiyu/verifier/service/statuslist/StatusListResolverAdapter.java) |

Specifications read at commit `c7663258` of swiyu-admin-ch.github.io on 2026-12-22.

## Legal basis

| Rule | Content | Basis |
| --- | --- | --- |
| Sale to minors | No supply of tobacco products to minors; vending machines only where minors have no access. The boards state this as «FOPH: sale from 18; cantons enforce». | TabPG [Art. 23 para. 1 and 3](https://www.fedlex.admin.ch/eli/cc/2024/457/de#art_23) |
| Age-check system | Required for sales through vending machines and the internet; amendment of 20 June 2025, not in force and not published in the Official Compilation as of 2026-12-22 | TabPG Art. 23a ([BBl 2025 2038](https://www.fedlex.admin.ch/eli/fga/2025/2038/de)) |
| Draft ordinance | The draft TabPV revision requires the check before the product is handed over and lists the e-ID among accepted proofs of age; consultation closed 20 March 2026, not adopted as of 2026-12-22 | Draft TabPV Art. 20e–20h ([consultation](https://www.fedlex.admin.ch/eli/fga/2025/3508/de)) |

Read on Fedlex on 2026-12-22.

## Open points

1. **Industry-standard trust framework.** Organisational, technical and semantic parts are all still to be created (see the note at the top).
2. **Photo at the till.** Required or optional is open on the board. A photo is an identifying claim and makes presentations linkable.
3. **Authorised issuers.** Which body approves and audits issuers and onboarding providers is open. Protected issuance via piTLS and piaTS is the swiyu mechanism; the board marks it as to be confirmed.
4. **Industry standard.** The common credential profile does not exist yet.
