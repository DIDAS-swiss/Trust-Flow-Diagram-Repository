---
id: tobacco-vm-a-eid-at-the-vending-machine
title: "Vending machine A: e-ID at the vending machine"
kind: flow
interaction_scope: multi-party
composition: composed
built_from:
  - basic-flow/unlinkable-presentation
data_mode: discrete
stage: draft
implementation: none
requested_claims: "age_over_18"
credentials:
  - "e-ID (fedpol, batch)"
protocols:
  - OpenID4VP 1.0 (swiss-profile-verification)
produces:
  - restricted-sale-permitted
use_cases:
  - https://github.com/DIDAS-swiss/use-case-repository/issues/5
source:
  board: "Age Verification Tobacco - Vending Machine"
  url: https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697684
  read: 2026-12-22
---

# Vending machine A: e-ID at the vending machine

The machine checks before it releases the product. No staff are on site.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Vending Machine](https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697684) on 2026-12-22. Use case: [#5 Check adulthood before dispensing tobacco](https://github.com/DIDAS-swiss/use-case-repository/issues/5).

The presentation of the e-ID is the [unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) block. This flow adds the channel, the requested claims, the governance named on the board and the open points.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| e-ID (fedpol, batch) | age_over_18 | Vending machine (unattended) |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Customer (e-ID in swiyu wallet)
    participant V as Vending machine (unattended verifier)
    participant T as Trust infrastructure (FOITT registries)
    participant F as fedpol (issuer of the e-ID)

    F->>T: 1 fedpol DID in the base registry, status list on the FOITT registry
    F->>W: 2 e-ID issued as a batch, one key pair per copy
    W->>W: 3 Wallet stores the batch and uses each copy once
    V->>W: 4 Customer chooses a product: QR code on the screen for this transaction, asks only for age_over_18
    W->>T: 5 Check the operator (verified name, published request)
    T-->>W: 6 Trust statement of the operator
    W->>W: 5 Show the operator's name, the customer confirms
    W->>V: 7 Fresh copy over Bluetooth (BLE): only age_over_18 = true
    V->>V: 8 Check fedpol signature, key binding and status
    T-->>V: 9 Whole status list, cached in the machine for offline use
    alt valid
        V->>V: 10 Release only this product within seconds, keep time, result and method
        V->>W: Cigarettes dispensed
    else error, status list too old or doubt
        V->>W: No sale
    end
```

## Governance named on the board

- e-ID Act and ordinance, FOITT runs the registries
- FOPH: sale from 18, cantons check the machines, including test purchases
- Industry standard: maximum age of the cached status list (open)
- Device approval: proximity, fail-safe, logging, who checks? (open)

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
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
| e-ID | fedpol issues the e-ID; the BIT runs the registers. The BGEID is not in force; see the [unlinkable presentation block](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md#governance) | BGEID [Art. 13](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_13), [Art. 2–3](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_2) (referendum text) |

Read on Fedlex on 2026-12-22.

## Open points

1. **Bluetooth and offline use.** The board presents over BLE and caches the status list for offline use. The Swiss Profile Verification specifies no BLE transport; the response is posted with `direct_post.jwt`, which needs a network path from the wallet to the verifier's response URI.
2. **Maximum age of the cached status list.** Open; to be set by the industry standard.
3. **Device approval.** Who approves machines for proximity, fail-safe and logging is open.
4. **Holder binding at an unattended machine.** The machine relies on key binding; see open point 3 of the [unlinkable presentation block](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md#open-points).
