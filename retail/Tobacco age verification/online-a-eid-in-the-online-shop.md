---
id: tobacco-online-a-eid-in-the-online-shop
title: "Online A: e-ID in the online shop"
kind: flow
interaction_scope: multi-party
composition: composed
built_from:
  - basic-flow/unlinkable-presentation
data_mode: discrete
stage: draft
implementation: none
requested_claims: "age_over_18, name"
credentials:
  - "e-ID (fedpol, batch)"
protocols:
  - OpenID4VP 1.0 (swiss-profile-verification)
produces:
  - restricted-sale-permitted
use_cases:
  - https://github.com/DIDAS-swiss/use-case-repository/issues/6
source:
  board: "Age Verification Tobacco - Online"
  url: https://miro.com/app/board/uXjVEIFQDWU=/?moveToWidget=3458764693362840863
  read: 2026-12-22
---

# Online A: e-ID in the online shop

Products may go into the basket; the check comes at checkout at the latest. The age check is linked to the name of the recipient. Promotions and advertising only towards verified adults.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Online](https://miro.com/app/board/uXjVEIFQDWU=/?moveToWidget=3458764693362840863) on 2026-12-22. Use case: [#6 Check adulthood at online tobacco checkout](https://github.com/DIDAS-swiss/use-case-repository/issues/6).

The presentation of the e-ID is the [unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) block. This flow adds the channel, the requested claims, the governance named on the board and the open points.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| e-ID (fedpol, batch) | age_over_18, name | Online shop |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Customer (browser and swiyu wallet)
    participant S as Online shop (verifier)
    participant T as Trust infrastructure (FOITT registries)
    participant F as fedpol (issuer of the e-ID)

    F->>T: 1 fedpol DID in the base registry, status list on the FOITT registry
    F->>W: 2 e-ID issued as a batch, one key pair per copy
    W->>W: 3 Wallet stores the batch and uses each copy once
    S->>W: 4 At checkout at the latest: ask for age_over_18 and name (QR code on desktop, app switch on the phone)
    W->>T: 5 Check the shop (verified name, published request)
    T-->>W: 6 Trust statement of the shop
    W->>W: 5 Show the shop's name, the customer confirms
    W->>S: 7 Fresh copy: age_over_18 and name, bound to this shop
    S->>S: 8 Check fedpol signature, key binding and status
    T-->>S: 9 Whole status list (cache possible)
    S->>S: 10 The name becomes the locked recipient name, the address comes from the form or a quick-pay service
    S->>S: 11 Keep time, result and method. «Verified» in the account only with consent, a name change removes it
    S->>W: Purchase completed, promotions possible from now on
    Note over S,W: Delivery: hand over only to the named recipient? (open)
```

## Governance named on the board

- e-ID Act and ordinance, FOITT runs the registries
- FOPH: advertising and promotions only towards verified adults
- FOITT can exclude verifiers that ask for too much (non-compliance list)
- Industry standard: reuse in the customer account only with consent
- Role of the post and couriers at delivery (open)

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
| Batch issuance, one key pair per copy | Specified. Batch issuance is recommended for privacy-relevant use cases, with at least 10 credentials per batch. The profile states that no wallet is guaranteed to use each copy only once, and that issuers and verifiers should not rely on it. | [Swiss Profile Issuance §12.2.4, §14.6, §14.A](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-issuance.md#L195-L197) |
| Wallet shows the verified name and the published request | Specified. The verifier **MUST** provide its Identity Trust Statement and the Verification Query Public Statement for the request, which states the purpose and the request publicly. | [Trust Protocol 2.0](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L174-L175), [vqPS](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L864-L870) |
| Copy bound to this verifier | Specified. The Key Binding JWT `aud` **MUST** be the `client_id` from the verifier's request. | [Swiss Profile VC §4.3](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-vc.md#L197-L199) |
| Status list loaded as a whole, cached | The swiyu verifier software fetches the whole status list. Its cache time defaults to 0; a cache for offline use is a deployment choice, and its maximum age is open on the boards. | [swiyu-verifier StatusListResolver](https://github.com/swiyu-admin-ch/swiyu-verifier/blob/0bf4cdc149ef7e0651c1ee82b1f5b2ce35518496/verifier-service/src/main/java/ch/admin/bj/swiyu/verifier/service/statuslist/StatusListResolverAdapter.java) |
| Exclusion of verifiers that ask for too much | Specified as a mechanism: the Non-Compliance Trust List Statement warns actors of known bad actors. The legal basis is BGEID Art. 23, not yet in force. | [Trust Protocol 2.0, ncTLS](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L946-L948) |

Specifications read at commit `c7663258` of swiyu-admin-ch.github.io on 2026-12-22.

## Legal basis

| Rule | Content | Basis |
| --- | --- | --- |
| Sale to minors | No supply of tobacco products to minors; vending machines only where minors have no access. The boards state this as «FOPH: sale from 18; cantons enforce». | TabPG [Art. 23 para. 1 and 3](https://www.fedlex.admin.ch/eli/cc/2024/457/de#art_23) |
| Age-check system | Required for sales through vending machines and the internet; amendment of 20 June 2025, not in force and not published in the Official Compilation as of 2026-12-22 | TabPG Art. 23a ([BBl 2025 2038](https://www.fedlex.admin.ch/eli/fga/2025/2038/de)) |
| Draft ordinance | The draft TabPV revision requires the check before the product is handed over and lists the e-ID among accepted proofs of age; consultation closed 20 March 2026, not adopted as of 2026-12-22 | Draft TabPV Art. 20e–20h ([consultation](https://www.fedlex.admin.ch/eli/fga/2025/3508/de)) |
| e-ID | fedpol issues the e-ID; the BIT runs the registers. The BGEID is not in force; see the [unlinkable presentation block](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md#governance) | BGEID [Art. 13](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_13), [Art. 2–3](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_2) (referendum text) |
| Advertising and promotions | The boards state that promotions and advertising may be directed only at verified adults (FOPH). This flow does not cite a legal basis for it | Consultation board; legal basis not cited |

Read on Fedlex on 2026-12-22.

## Open points

1. **Name disclosed.** The shop requests the name with the age. The presentation identifies the customer to the shop, so the unlinkability of the batch protects only against linking across verifiers, not within this shop.
2. **Delivery.** Whether the parcel may be handed over only to the named recipient, and the role of the post and couriers, is open.
3. **Stored status.** «Verified» in the customer account only with consent; how long it may be reused is for the industry standard.
