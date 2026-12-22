---
id: tobacco-vm-b-private-age-credential-at-the-vending-machine
title: "Vending machine B: private age credential at the vending machine"
kind: flow
interaction_scope: multi-party
composition: atomic
data_mode: discrete
stage: draft
implementation: none
requested_claims: "age_over_18"
credentials:
  - "Private age credential (issued as in Online B or Point of sale B)"
protocols:
  - OpenID4VP 1.0 (swiss-profile-verification)
  - OpenID4VCI 1.0 (swiss-profile-issuance)
produces:
  - restricted-sale-permitted
use_cases:
  - https://github.com/DIDAS-swiss/use-case-repository/issues/5
source:
  board: "Age Verification Tobacco - Vending Machine"
  url: https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697685
  read: 2026-12-22
---

# Vending machine B: private age credential at the vending machine

The same private age credential as online or at the till, reused at the machine. No staff and no photo; a face comparison only as a local option.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Vending Machine](https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697685) on 2026-12-22. Use case: [#5 Check adulthood before dispensing tobacco](https://github.com/DIDAS-swiss/use-case-repository/issues/5).

> **Requires a new industry-standard trust framework.** This flow does not rest on the e-ID and its legal basis. It depends on a trust framework for private age credentials that does not exist yet, with three parts:
>
> - **Organisational:** a body that governs the framework and approves and audits issuers and onboarding providers.
> - **Technical:** a protected credential type in the swiyu trust infrastructure, with a piTLS for the type and a piaTS per authorised issuer.
> - **Semantic:** a common credential profile (schema and claim names, at least `age_over_18` and the name) that every issuer follows.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| Private age credential (issued as in Online B or Point of sale B) | age_over_18 | Vending machine (unattended) |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Customer (swiyu or certified wallet)
    participant V as Vending machine (unattended verifier)
    participant T as Trust infrastructure (FOITT registries)
    participant I as Issuer of the private credential

    I->>W: 1 Credential already issued, for example online (Online B) or at a customer service desk (Point of sale B)
    I->>T: 2 Issuer DID and status list published
    W->>W: 3 Wallet holds the batch, each copy with its own key pair
    V->>W: 4 Customer chooses a product: QR code, asks only for age_over_18
    W->>T: 5 Check the operator, show its name
    W->>V: 6 Fresh copy over Bluetooth (BLE): only age_over_18
    V->>V: 7 Check issuer signature, key binding and status (whole list, cached)
    V->>V: 8 Option: local face comparison, no storage, open source. Keep time, result and method
    V->>W: Cigarettes dispensed
```

## Governance named on the board

- Industry standard for private age credentials, authorised issuers: piTLS for the type and a piaTS per issuer (Trust Protocol 2.0, to be confirmed)
- FOPH: sale from 18, cantons check the machines
- Local biometrics: open source, auditable, no cloud, who checks? (open)

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
| Only authorised issuers for the private age credential | Mechanism specified: a credential type is protected if its `vct` is on the active piTLS, and its issuers need a piaTS. Today both statements come from the one trust statement issuer of the trust registry. The boards mark this as to be confirmed. | [Trust Protocol 2.0, protected issuance](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L67-L73), [Swiss Profile Trust](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-trust.md#L65) |
| Batch issuance, one key pair per copy | Specified. Batch issuance is recommended for privacy-relevant use cases, with at least 10 credentials per batch. The profile states that no wallet is guaranteed to use each copy only once, and that issuers and verifiers should not rely on it. | [Swiss Profile Issuance §12.2.4, §14.6, §14.A](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-issuance.md#L195-L197) |
| Wallet shows the verified name and the published request | Specified. The verifier **MUST** provide its Identity Trust Statement and the Verification Query Public Statement for the request, which states the purpose and the request publicly. | [Trust Protocol 2.0](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L174-L175), [vqPS](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/trust-protocol-v2-0.md#L864-L870) |
| Presentation over Bluetooth (BLE) | Not specified. The response mode **MUST** be `direct_post.jwt`, a post to the verifier's response URI. The profile mentions proximity use cases only for verifier authentication by a Verifier Attestation JWT. | [Swiss Profile Verification §8](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-verification.md#L153-L156), [§12](https://github.com/swiyu-admin-ch/swiyu-admin-ch.github.io/blob/c7663258c51d5c506d2a7578ff6d806ae18d4af5/_specifications/swiss-profile-verification.md#L209-L212) |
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
2. **Bluetooth.** As in Vending machine A, BLE is not a transport the Swiss Profile Verification specifies.
3. **Face comparison.** A local option on the board. The private credential would have to carry a portrait for it, which the common profile (age_over_18, name) does not include. Who audits the biometric component is open.
4. **Authorised issuers.** As in Point of sale B.
