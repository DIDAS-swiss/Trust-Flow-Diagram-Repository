---
id: tobacco-online-c-customer-card-and-age-credential
title: "Online C (proposal): customer card and age credential combined"
kind: flow
interaction_scope: multi-party
composition: atomic
data_mode: discrete
stage: draft
implementation: none
requested_claims: "customer number (card), age_over_18, name (age credential)"
credentials:
  - "Customer card (retailer) and age credential (e-ID or industry-standard credential)"
protocols:
  - OpenID4VP 1.0 (swiss-profile-verification)
produces:
  - restricted-sale-permitted
use_cases:
  - https://github.com/DIDAS-swiss/use-case-repository/issues/6
source:
  board: "Age Verification Tobacco - Online"
  url: https://miro.com/app/board/uXjVEIFQDWU=/?moveToWidget=3458764693362840865
  read: 2026-12-22
---

# Online C (proposal): customer card and age credential combined

A proposal from the review call: the shop asks for the customer card and the age credential in one step.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Online](https://miro.com/app/board/uXjVEIFQDWU=/?moveToWidget=3458764693362840865) on 2026-12-22. Use case: [#6 Check adulthood at online tobacco checkout](https://github.com/DIDAS-swiss/use-case-repository/issues/6).

> **Requires a new industry-standard trust framework.** The variant of this flow that uses an industry-standard age credential instead of the e-ID does not rest on the e-ID and its legal basis. It depends on a trust framework for private age credentials that does not exist yet, with three parts:
>
> - **Organisational:** a body that governs the framework and approves and audits issuers and onboarding providers.
> - **Technical:** a protected credential type in the swiyu trust infrastructure, with a piTLS for the type and a piaTS per authorised issuer.
> - **Semantic:** a common credential profile (schema and claim names, at least `age_over_18` and the name) that every issuer follows.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| Customer card (retailer) and age credential (e-ID or industry-standard credential) | customer number (card), age_over_18, name (age credential) | Retailer (shop and customer card issuer) |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Customer (wallet)
    participant R as Retailer (shop and customer card issuer)
    participant T as Trust infrastructure (FOITT registries)
    participant A as Issuer of the age credential (fedpol or industry-standard issuer)

    A->>W: 1 Age credential already in the wallet: e-ID or industry-standard age credential (batch)
    R->>W: 2 Customer card as a credential: customer number, no batch, the number links purchases anyway
    W->>W: 3 Wallet holds both credentials
    R->>W: 4 At checkout, one request: customer number (card) and age_over_18 and name (age credential)
    W->>T: 5 Check the shop, show both parts of the request, the customer confirms
    W->>R: 6 Present both credentials together, each bound to this shop
    R->>R: 7 Check both signatures, key bindings and status
    T-->>R: 8 Status lists of both issuers
    R->>R: 9 Link the purchase to the account via the card number, the name becomes the recipient name
    R->>W: Purchase completed, loyalty benefits possible for verified adults
```

## Governance named on the board

- Age credential: e-ID or industry standard (common schema)
- The customer card is the retailer's own credential, it may carry age_over_18 only if it follows the industry standard
- Open: does the swiyu profile allow two credentials in one request (DCQL)? To be checked
- Open: the two credentials are bound to different keys, how is it shown that they belong to the same person?
- Link to the account only with consent, the age proof stays separate from the profile

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
| Two credentials in one request | **Not supported.** `multiple` is NOT SUPPORTED and only a single credential can be used in a verification. | [Swiss Profile Verification §6.1](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-verification.md#L130-L132) |
| Wallet shows the verified name and the published request | Specified. The verifier **MUST** provide its Identity Trust Statement and the Verification Query Public Statement for the request, which states the purpose and the request publicly. | [Trust Protocol 2.0](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L174-L175), [vqPS](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L864-L870) |
| Copy bound to this verifier | Specified. The Key Binding JWT `aud` **MUST** be the `client_id` from the verifier's request. | [Swiss Profile VC §4.3](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-vc.md#L197-L199) |
| Batch issuance, one key pair per copy | Specified. Batch issuance is recommended for privacy-relevant use cases, with at least 10 credentials per batch. The profile states that no wallet is guaranteed to use each copy only once, and that issuers and verifiers should not rely on it. | [Swiss Profile Issuance §12.2.4, §14.6, §14.A](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-issuance.md#L195-L197) |

Specifications read at commit `c7663258` of swiyu-admin-ch.github.io on 2026-12-22.

## Legal basis

| Rule | Content | Basis |
| --- | --- | --- |
| Sale to minors | No supply of tobacco products to minors; vending machines only where minors have no access. The boards state this as «FOPH: sale from 18; cantons enforce». | TabPG [Art. 23 para. 1 and 3](https://www.fedlex.admin.ch/eli/cc/2024/457/de#art_23) |
| Age-check system | Required for sales through vending machines and the internet; amendment of 20 June 2025, not in force and not published in the Official Compilation as of 2026-12-22 | TabPG Art. 23a ([BBl 2025 2038](https://www.fedlex.admin.ch/eli/fga/2025/2038/de)) |
| Draft ordinance | The draft TabPV revision requires the check before the product is handed over and lists the e-ID among accepted proofs of age; consultation closed 20 March 2026, not adopted as of 2026-12-22 | Draft TabPV Art. 20e–20h ([consultation](https://www.fedlex.admin.ch/eli/fga/2025/3508/de)) |
| Advertising and promotions | The boards state that promotions and advertising may be directed only at verified adults (FOPH). This flow does not cite a legal basis for it | Consultation board; legal basis not cited |

Read on Fedlex on 2026-12-22.

## Open points

1. **Industry-standard trust framework.** Organisational, technical and semantic parts are all still to be created (see the note at the top). This applies to the variant with an industry-standard age credential.
2. **Two credentials in one request: answered.** The board asks whether the swiyu profile allows it. It does not: the Swiss Profile Verification supports a single credential per verification (§6.1). As specified today, the flow needs two verifications in sequence, or a customer card that itself carries `age_over_18` under the industry standard.
3. **Same person.** The two credentials are bound to different keys. Nothing in the presentation shows that they belong to the same person; with two verifications in sequence this gap remains.
4. **Linkability.** The customer number links all purchases by design; the batch of the age credential does not change that within this shop.
