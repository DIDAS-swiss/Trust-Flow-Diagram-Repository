---
id: tobacco-vm-c-eid-at-the-bar-then-token
title: "Vending machine C: e-ID at the bar via Check-App, then a token"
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
  url: https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697686
  read: 2026-12-22
---

# Vending machine C: e-ID at the bar via Check-App, then a token

Bar staff check the guest with a Check-App before they hand out a token for the machine. The e-ID check adds to today's token at the bar; it does not replace it.

**Draft from the tobacco age verification consultation**, a starting point for test flows, not a reference flow. Transcribed from the board [Age Verification Tobacco - Vending Machine](https://miro.com/app/board/uXjVEIFIKOg=/?moveToWidget=3458764693362697686) on 2026-12-22. Use case: [#5 Check adulthood before dispensing tobacco](https://github.com/DIDAS-swiss/use-case-repository/issues/5).

The presentation of the e-ID is the [unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) block. This flow adds the channel, the requested claims, the governance named on the board and the open points.

| Credential | Requested claims | Verifier |
| --- | --- | --- |
| e-ID (fedpol, batch) | age_over_18 | Bar staff with a Check-App (registered verifier) |

## Diagram

Step numbers follow the board.

```mermaid
sequenceDiagram
    participant W as Guest (e-ID in swiyu wallet)
    participant B as Bar staff (Check-App)
    participant V as Vending machine (token mode)
    participant T as Trust infrastructure (FOITT registries)
    participant F as fedpol (issuer of the e-ID)

    F->>T: 1 fedpol DID and status list published, the Check-App is a registered verifier
    F->>W: 2 e-ID issued as a batch, one key pair per copy
    W->>W: 3 Wallet stores the batch and uses each copy once
    W->>B: 4 Guest wants cigarettes from the machine and asks at the bar for a token
    B->>W: 5 Check-App shows a QR code, asks only for age_over_18
    W->>W: 6 Check the verifier (the Check-App), show its name, the guest confirms
    W->>B: 7 Fresh copy with its own key pair: only age_over_18 = true
    B->>B: 8 Check fedpol signature, key binding and status, show green or red
    T-->>B: 9 Whole status list, cached by the app
    alt green
        B->>W: 10 Token for immediate use
        W->>V: Token inserted, cigarettes dispensed
    else red, error or doubt
        B->>W: No token
    end
```

## Governance named on the board

- e-ID Act and ordinance, FOITT runs the registries
- FOPH: sale from 18, cantons check, including test purchases
- Contract between operator and venue: who checks, who is liable? (open)
- Variant: the Check-App could also check private age credentials (Point of sale B) once that check is built into the app, to be clarified with the federal e-ID team
- Token rule: only after a green check, never leave it on the machine

## Check against the swiyu specifications

| Board | swiyu | Source |
| --- | --- | --- |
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
| e-ID | fedpol issues the e-ID; the BIT runs the registers. The BGEID is not in force; see the [unlinkable presentation block](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md#governance) | BGEID [Art. 13](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_13), [Art. 2–3](https://www.fedlex.admin.ch/eli/fga/2025/20/de#art_2) (referendum text) |

Read on Fedlex on 2026-12-22.

## Open points

1. **Liability.** Who checks and who is liable between machine operator and venue is open.
2. **Token.** The token is not bound to the person; passing it on after a green check is the residual risk the token rule addresses.
3. **Private credentials in the Check-App.** A variant to be clarified with the federal e-ID team.
