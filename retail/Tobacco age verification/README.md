# Tobacco age verification

Draft flows from the industry consultation on age verification for tobacco
products, which DIDAS carries out for the Federal Office of Public Health
(FOPH). They cover three channels, point of sale, vending machine and online,
each with a variant that uses the e-ID and a variant that uses a private age
credential.

> Drafts and a starting point for test flows, not reference flows. Not an
> official flow of the swiyu team or any other authority. Work in progress, for
> discussion purposes only.

Source boards, read on 2026-12-22:
[Point of Sale](https://miro.com/app/board/uXjVEIFb1BY=/),
[Vending Machine](https://miro.com/app/board/uXjVEIFIKOg=/),
[Online](https://miro.com/app/board/uXjVEIFQDWU=/).

## Flows

| Flow | Channel | Credential | Requested claims | Builds on | Use case |
| --- | --- | --- | --- | --- | --- |
| [Point of sale A: e-ID at the till](./pos-a-eid-at-the-till.md) | Point of sale | e-ID | `age_over_18` | [Unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) | [#3](https://github.com/DIDAS-swiss/use-case-repository/issues/3) |
| [Point of sale B: private age credential at the till](./pos-b-private-age-credential-at-the-till.md) | Point of sale | Private age credential | `age_over_18`, photo if required | Industry-standard trust framework (missing) | [#3](https://github.com/DIDAS-swiss/use-case-repository/issues/3) |
| [Vending machine A: e-ID at the vending machine](./vm-a-eid-at-the-vending-machine.md) | Vending machine | e-ID | `age_over_18` | [Unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) | [#5](https://github.com/DIDAS-swiss/use-case-repository/issues/5) |
| [Vending machine B: private age credential at the vending machine](./vm-b-private-age-credential-at-the-vending-machine.md) | Vending machine | Private age credential | `age_over_18` | Industry-standard trust framework (missing) | [#5](https://github.com/DIDAS-swiss/use-case-repository/issues/5) |
| [Vending machine C: e-ID at the bar via Check-App, then a token](./vm-c-eid-at-the-bar-then-token.md) | Vending machine | e-ID, then a token | `age_over_18` | [Unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) | [#5](https://github.com/DIDAS-swiss/use-case-repository/issues/5) |
| [Online A: e-ID in the online shop](./online-a-eid-in-the-online-shop.md) | Online | e-ID | `age_over_18`, name | [Unlinkable presentation](../../basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) | [#6](https://github.com/DIDAS-swiss/use-case-repository/issues/6) |
| [Online B: private age credential in the online shop](./online-b-private-age-credential-in-the-online-shop.md) | Online | Private age credential | `age_over_18`, name | Industry-standard trust framework (missing) | [#6](https://github.com/DIDAS-swiss/use-case-repository/issues/6) |
| [Online C (proposal): customer card and age credential combined](./online-c-customer-card-and-age-credential.md) | Online | Customer card and age credential | customer number, `age_over_18`, name | e-ID or industry-standard trust framework (missing) | [#6](https://github.com/DIDAS-swiss/use-case-repository/issues/6) |

## The flows without the e-ID need a new trust framework

The B variants, and Online C where it uses an industry-standard age credential,
do not rest on the e-ID and its legal basis. They depend on an
industry-standard trust framework for private age credentials that does not
exist yet. It has three parts:

- **Organisational:** a body that governs the framework and approves and audits
  issuers and onboarding providers. The boards leave open which body.
- **Technical:** a protected credential type in the swiyu trust
  infrastructure. Trust Protocol 2.0 provides the mechanism: the type is listed
  in a Protected Issuance Trust List Statement (piTLS), and each authorised
  issuer holds a Protected Issuance Authorization Trust Statement (piaTS).
  Today both statements are issued by the one trust statement issuer of the
  trust registry; the boards mark this as to be confirmed.
- **Semantic:** a common credential profile, with schema and claim names, at
  least `age_over_18` and the name, that every issuer follows.

## Findings from the check against the swiyu specifications

Each flow has its own table. Two findings concern several flows:

1. **Two credentials in one request are not supported.** Online C asks for the
   customer card and the age credential in one request. The Swiss Profile
   Verification supports a single credential per verification (§6.1).
2. **Bluetooth is not a specified transport.** Point of sale A and Vending
   machine A and B present over Bluetooth (BLE). The Swiss Profile Verification
   requires the response to be posted with `direct_post.jwt` and specifies no
   BLE transport.

The boards also state that the wallet uses each copy of a batch once. The Swiss
Profile Issuance does not guarantee this (§14.6).

## Legal basis

TabPG Art. 23 (sale to minors, vending machines) is in force. The age-check
system of TabPG Art. 23a (amendment of 20 June 2025) and the revised TabPV are
not in force as of 2026-12-22. The BGEID is not in force. Each flow cites the
provisions it relies on.

## Contributors

- Daniel Säuberli
