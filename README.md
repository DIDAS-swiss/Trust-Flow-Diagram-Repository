# Trust flows by sector: the Swiss trust infrastructure in use

Link to the Website [Trust Flow Diagram Repository](https://didas-swiss.github.io/Trust-Flow-Diagram-Repository/)

This repository shows **how trust and data move** in different real-world use cases of the Swiss e-ID. Each flow visualizes who exchanges what with whom, which protocols are used, and where trust decisions actually happen (wallet, verifier, relying party, identity provider etc.).

**Disclaimer:** These are not official flows of the swiyu team or any other authority. This applies in particular to the Basic Flow. This is a work in progress, for discussion purposes only — diagrams may be updated and republished over time as discussions continue and the trust flows evolve.

## Why this repo exists

The Swiss e-ID trust infrastructure looks similar on paper across use cases — issue a credential, hold it in a wallet, present it, verify it — but the details differ a lot depending on context. This repo collects concrete, worked examples so that "how does trust actually flow here and how do we implement the end-points" has a diagram to point to instead of a vague description.

## Flows

Every flow is filed under a sector and a use case family. Sector directories are
named after their [NOGA 2025](https://www.kubb-tool.bfs.admin.ch/en) division,
so that "banking", "finance" and "financial services" cannot become three
directories for one sector. [`CLASSIFICATION.md`](./CLASSIFICATION.md)
describes the convention and the `sector.yaml` each sector carries; the
divisions are codified in [`noga-2025.yaml`](./noga-2025.yaml):

```bash
python3 scripts/check-classification.py --noga insurance
```

[`basic-flow/`](./basic-flow) is the reference model: the trust infrastructure
end to end, including the underlying data, protocols and cryptography, published
as an [interactive diagram](https://didas-swiss.github.io/Trust-Flow-Diagram-Repository/basic-flow/).
The other flows abstract some of these steps; `basic-flow` shows what happens
inside them.

<!-- flow-index:start -->
| Sector | NOGA | Use case family | Flow | Stage | Implementation |
| --- | --- | --- | --- | --- | --- |
| [Basic flow](./basic-flow) | Reference | The trust infrastructure itself | [Registration and trust setup](./basic-flow) | Draft | None |
|  |  |  | [Credential issuance](./basic-flow) | Draft | None |
|  |  |  | [Credential verification](./basic-flow) | Draft | None |
| [Basic flow](./basic-flow) | Reference | Unlinkable presentation of the e-ID | [Unlinkable presentation of the e-ID](./basic-flow/Unlinkable%20e-ID%20use/unlinkable-presentation.md) | Draft | None |
|  |  |  | [Unlinkable e-ID use at a nightclub, hotel, Coop, vending machine, adult website and Swisscom](./basic-flow/Unlinkable%20e-ID%20use/six-verifier-walkthrough.md) | Draft | None |
| [Retail](./retail) | 47 | Age-restricted sale | [Coop beer sale](./retail/coop-beer-sale.md) | Draft | None |
|  |  |  | [Cigarette vending machine](./retail/cigarette-vending-machine.md) | Draft | None |
| [Retail](./retail) | 47 | Tobacco age verification | [Point of sale A: e-ID at the till](./retail/Tobacco%20age%20verification/pos-a-eid-at-the-till.md) | Draft | None |
|  |  |  | [Point of sale B: private age credential at the till](./retail/Tobacco%20age%20verification/pos-b-private-age-credential-at-the-till.md) | Draft | None |
|  |  |  | [Vending machine A: e-ID at the vending machine](./retail/Tobacco%20age%20verification/vm-a-eid-at-the-vending-machine.md) | Draft | None |
|  |  |  | [Vending machine B: private age credential at the vending machine](./retail/Tobacco%20age%20verification/vm-b-private-age-credential-at-the-vending-machine.md) | Draft | None |
|  |  |  | [Vending machine C: e-ID at the bar via Check-App, then a token](./retail/Tobacco%20age%20verification/vm-c-eid-at-the-bar-then-token.md) | Draft | None |
|  |  |  | [Online A: e-ID in the online shop](./retail/Tobacco%20age%20verification/online-a-eid-in-the-online-shop.md) | Draft | None |
|  |  |  | [Online B: private age credential in the online shop](./retail/Tobacco%20age%20verification/online-b-private-age-credential-in-the-online-shop.md) | Draft | None |
|  |  |  | [Online C (proposal): customer card and age credential combined](./retail/Tobacco%20age%20verification/online-c-customer-card-and-age-credential.md) | Draft | None |
| [Accommodation](./accommodation) | 55 | Guest registration | [Hotel check-in](./accommodation/hotel-check-in.md) | Draft | None |
| [Food and beverage](./food-and-beverage) | 56 | Venue entry | [Nightclub entry](./food-and-beverage/nightclub-entry.md) | Draft | None |
| [Telecommunications](./telecommunications) | 61 | Subscriber identification | [SIM registration](./telecommunications/sim-registration.md) | Draft | None |
| [Banking](./banking) | 64 | KYC credential | [Online onboarding and KYC credential issuance](./banking/KYC%20Credential/Online%20Onboarding%20%26%20KYC%20Credential%20Issuance.svg) | Draft | None |
|  |  |  | [KYC credential sharing](./banking/KYC%20Credential/KYC%20Credential%20Sharing.svg) | Draft | None |
|  |  |  | [Re-KYC periodic reevaluation](./banking/KYC%20Credential/Re-KYC%20Periodic%20Reevaluation.svg) | Draft | None |
| [Banking](./banking) | 64 | Re-identification after a forgotten password | [Online banking re-identification](./banking/Re-Identification%20After%20Forgotten%20Password/Online%20Banking%20Reidentification%20V1%20-%20Online%20Banking%20Reidentification.svg) | Draft | None |
| [Banking](./banking) | 64 | Re-identification at the age of majority | [QES for 18-year-old re-identification](./banking/Re-Identification%20at%20Age%20of%20Majority/QES%20for%2018%20year%20old%20re-identification.svg) | Draft | None |
| [Education](./education) | 85 | Certificates and enrolment | [High school certificate issuance](./education/High%20school%20Certificate%20Issuance.svg) | Draft | None |
|  |  |  | [University immatriculation](./education/University%20immatriculation.svg) | Draft | None |
|  |  |  | [Issuing a Matura credential without the e-ID (DIDAS proposal)](./education/Matura%20credential%20issuance%20without%20e-ID.md) | Draft | None |
| [Health](./health) | 86 | Immunization and vaccination records | [Becoming an actor in the health trust domain](./health/flows/F-01-actor-onboarding.md) | Draft | Prototype |
|  |  |  | [Recording an administered dose](./health/flows/F-02-immunization-issuance.md) | Draft | Prototype |
|  |  |  | [Presenting vaccination evidence with minimal disclosure](./health/flows/F-03-immunization-minimal-disclosure.md) | Draft | Prototype |
|  |  |  | [Check-in at the practice](./health/flows/F-04-practice-check-in.md) | Draft | Prototype |
|  |  |  | [Prescription and its redemption](./health/flows/F-05-prescription-redemption.md) | Draft | Prototype |
|  |  |  | [Correction, suspension and revocation](./health/flows/F-06-lifecycle-and-correction.md) | Draft | Prototype |
|  |  |  | [Projecting a presented credential into FHIR and openEHR](./health/flows/F-07-model-projection.md) | Draft | Prototype |
|  |  |  | [Assembling an International Patient Summary from held credentials](./health/flows/F-08-patient-summary.md) | Draft | None |
|  |  |  | [Secondary use under revocable research consent](./health/flows/F-09-secondary-use.md) | Draft | None |
|  |  |  | [Wearables and continuous data](./health/flows/F-10-continuous-data.md) | Draft | None |
| [Health](./health) | 86 | Population health statistics | [Answering the national coverage survey](./health/flows/F-11-coverage-survey.md) | Draft | None |

Stage and implementation are defined in [GOVERNANCE.md](./GOVERNANCE.md).

37 flows. Generated from the `sector.yaml` files by `scripts/build-flow-index.py`; do not edit the table by hand.
<!-- flow-index:end -->

## License

| What | License |
|---|---|
| The diagrams and models — the LikeC4 model in [`basic-flow/`](./basic-flow), the diagrams under [`banking/`](./banking) and [`education/`](./education), and the README prose | [CC BY 4.0](./LICENSE-CONTENT) |
| The software — GitHub Actions workflows, `index.html`, `assets/style.css`, build configuration | [MIT](./LICENSE) |

Reuse the diagrams freely, including commercially and in modified form, as long
as you attribute:

> DIDAS Trust Flow Diagrams, DIDAS — Digital Identity and Data Sovereignty Association, https://github.com/DIDAS-swiss/Trust-Flow-Diagram-Repository

LikeC4 model files are treated as content rather than software: they are
diagrams-as-code, and the creative work in them is the flow itself.

The flows are derived from external specifications (swiyu, OID4VCI/OID4VP,
SD-JWT VC, W3C VC/DID), and the generated site under
`basic-flow/likec4-basic-flow/` bundles third-party code and fonts. Those
sources and their terms are listed in [NOTICE.md](./NOTICE.md).

