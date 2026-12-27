# EDIC LDT Reference Architecture — ArchiMate models (baseline v2.1, WP6 extension v2.2, agent extension v2.3, 27 December 2026)

This folder holds machine-readable ArchiMate models of the LDT CitiVERSE EDIC Reference Architecture. They are contributed by iLabs Technologies B.V. as a draft for discussion. They do not replace the ReSpec document or the HTML ArchiMate views in this repository.

## Models

| Folder | Model | Elements / relationships / views |
|---|---|---|
| `baseline/` | Baseline LDT solution layer: 27 EDIC building blocks (ABBs), 13 interoperability specifications and 12 solution building blocks (SBBs) | 81 / 150 / 5 |
| `wp6-extension/` | Baseline plus the LDT4SSC WP6 extension for verifiable impact claims (see below). Current: **v2.2** (12 Dec 2026); v2.1 files kept for comparison | 103 / 219 / 5 (v2.1: 101 / 209 / 5) |
| `agent-extension/` | WP6 extension v2.2 plus the agent extension for AI agents that question a twin (see below). **v2.3** (27 Dec 2026): a proposal by iLabs that the EDIC has not reviewed | 125 / 289 / 5 |

Each folder contains:

- `*.archimate` — the master model; open it in [Archi](https://www.archimatetool.com/).
- `*_exchange.xml` — the **solution model** in Open Group ArchiMate Exchange Format 3.1, with ABBs and SBBs.
- `*_definition_exchange.xml` — the **definition model**, with ABBs only.
- The validation reports: `*.tar.xml` (GITB TAR format) and `*.summary.json`, together with `SUMMARY.json` and `DEFINITION_SPLIT.json`.

The five views follow the EIRA LOST structure: Legal, Organisational, Semantic, Technical-application and Technical-infrastructure.

## Validation

Every check passed with **0 errors and 0 warnings**: baseline v2.1 on 10 December 2026, WP6 extension v2.2 on 12 December 2026 (00:16 CET), agent extension v2.3 on 27 December 2026 (14:48 CET):

| Check | Engine | Input | Baseline v2.1 | WP6 extension v2.2 | Agent extension v2.3 |
|---|---|---|---|---|---|
| ArchiMate 3.1 XSD | Open Group schemas | solution model | valid | valid | valid |
| LDT rules LDT-001…007 | ldt-archimate-mcp | solution model | SUCCESS | SUCCESS | SUCCESS |
| LDT Schematron LDT-S01… | ldt-archimate-mcp | solution model | SUCCESS | SUCCESS | SUCCESS |
| `solution_completeness_basic.7_0_0` | European Commission ITB EIRA/eGovERA validator | solution model | SUCCESS | SUCCESS | SUCCESS |
| `solution_conformance4.7_0_0` (Business Agnostic) | European Commission ITB EIRA/eGovERA validator | solution model | SUCCESS | SUCCESS | SUCCESS |
| `definition_completeness4.7_0_0` | European Commission ITB EIRA/eGovERA validator | definition model | SUCCESS | SUCCESS | SUCCESS |

Before building v2.2, the v2.1 WP6 extension was rebuilt from its catalogue with the same pipeline and gave the same counts (101 / 209 / 5) and the same results, so the pipeline is reproducible. Before building v2.3, the v2.2 WP6 extension was rebuilt the same way on 27 December 2026 and gave its published counts (103 / 219 / 5) and results.

The Commission validator was reached at `https://www.itb.ec.europa.eu/eira/api/validation`. Its full reports are in each model folder.

### Modelling conventions you should know about

1. **Definition and solution models are separate.** The `definition_completeness` check expects building blocks only: any SBB in a definition model is reported under eGovERA-008. So each layer is published as an ABB-only definition model and a full solution model. The `.archimate` master holds both.
2. **`dct:type` uses the `egovera:` namespace, which the definition check requires (eGovERA-006).**
   - EDIC authorship stays explicit: every EDIC element has a PURI under `https://ilabs.ai/id/edic-ldt/` and `eira:definitionSource` "LDT CitiVERSE EDIC".
   - Local rule LDT-S01 accepts `egovera:` only together with such a PURI; see `tooling/ldt_rules.sch.diff`.
3. **Three EDIC ABBs specialise EIRA-core parents.** The validator's reference list does not yet contain the eGovERA capabilities or the 2026 EIRA *Trusted Issuers Registry*. The precise concept is kept as `skos:closeMatch`.

| EDIC ABB | Specialises | `skos:closeMatch` |
|---|---|---|
| Local Digital Twin Capability | EIRA *Digital Business Capability* | eGovERA *Digital Twin* |
| Twin Data Management Capability | EIRA *Digital Business Capability* | eGovERA *Data Management* |
| Trusted Issuers Registry (Twin) | EIRA *Trust Service Provisioning* | EIRA *Trusted Issuers Registry* |

These parents will move back to the precise concepts once the validator's reference list includes them.

## WP6 extension: verifiable impact claims

The extension adds 18 catalogue entries (16 in v2.1, 2 more in v2.2). They describe how a CO₂ measurement credential (SD-JWT VC, OpenID4VCI) is ordered, issued, held and presented as an impact claim on the EU LDT Marketplace.

- **ABBs:**
  - Credential Holder Service (Twin)
  - Credential Status List Service (Twin)
  - Issuer Signing Key Custody (Twin)
  - Publisher-to-Agent Delegation (Twin) — proposed
- **Specifications:**
  - EUDI Wallet Architecture and Reference Framework
  - European Business Wallets proposal COM(2025) 838 — draft profile only, the regulation is not adopted
  - DIIP v5 (FIDES)
  - OAuth 2.0 `private_key_jwt` (RFC 7523)
  - credential offer protection
  - ISO 23795-1:2022 and EN ISO 14083:2023
- **SBBs:**
  - iLabs Credential Holder Service
  - iLabs Open-Source Credential Verifier
  - Marketplace impact-claim verification
  - FHC QA Keycloak (order authentication)
  - LDT4SSC CO₂ Token Issuer prototype
  - itb.ilabs.ai conformity suites C1–C3 (EUDI ARF and Business Wallet)
  - iLabs LDT Marketplace Agent (Toolbox agent 1.2.0 + iLabs patches) — new in v2.2
- **Specification new in v2.2:** LDT4SSC impact-claim presentation (TR1 3.3.2)

### Changes in v2.2 (12 December 2026)

| Catalogue entry | Change | Why |
|---|---|---|
| iLabs LDT Marketplace Agent (Toolbox agent 1.2.0 + iLabs patches) | **new SBB**, realises Twin Orchestration Service and Twin Marketplace Service; EUPL-1.2 | iLabs now builds the agent from the public code (`code.europa.eu/ldt-toolbox/eu_ldt_marketplace`, tag 1.2.0) with patches P1–P5, so publishers can declare the credential issuer and type on publish |
| LDT4SSC impact-claim presentation (TR1 3.3.2) | **new specification**, binds Credential Holder Service, Credential Verification Service and Twin Marketplace Service | the presentation contract the joint test exercises: nonce endpoint, body `{offeringId, credential}`, answer codes |
| iLabs Credential Holder Service | description updated | wp6-agent 0.3.0 presents with the TR1 body |
| itb.ilabs.ai conformity suites C1–C3 | description updated | C2 now tests the Marketplace presentation as implemented; OpenID4VP/DCQL recorded as a gap against the ARF (agreed with Nunsys, 11 Dec 2026) |
| LDT Toolbox Deployment Agent | licence `EUPL-1.2 [CHECK]` → `EUPL-1.2` | read from the LICENSE file of the public 1.2.0 release |

## Agent extension: AI agents that question a twin

The extension adds 18 catalogue entries on top of the WP6 extension v2.2. They describe how an AI agent asks a twin a question for a named party, what the twin checks before it answers, what an answer is pinned to, and how an AI system is tried inside a twin before it is let in. It is a proposal by iLabs for discussion; the EDIC has not reviewed it.

| New ABB | Specialises (EIRA) | View | MIM |
|---|---|---|---|
| Twin Question Answering Service | Knowledge Discovery | Technical, application | MIM8 |
| Agent Mandate Verification Service (Twin) | Authorization | Technical, application | MIM6 |
| Twin Answer Audit Service | Audit | Technical, application | MIM6 |
| AI System Trial Service (Twin) | Conformance Testing | Technical, application | MIM5 |
| AI Agent acting for a Party (Twin) | Digital Public Service Machine Agent | Organisational | MIM4 |
| Twin Scene Passport | Metadata | Semantic | MIM7 |
| Holder Key Custody (Twin) | Secrets & Key Management Service | Technical, infrastructure | MIM6 |

- **Specifications:**
  - Model Context Protocol (MCP)
  - OAuth 2.0 JWT access token (RFC 9068) with the actor claim of Token Exchange (RFC 8693)
  - Signature algorithm agility for tokens (RFC 7518, RFC 8037, RFC 9964): the algorithm is a setting of the verifier, and the list includes the post-quantum ML-DSA
  - Key attestation (OpenID4VCI 1.0, appendix D; ISO/IEC 18045 attack potential): how a signing key is held
  - SECDSA (Split-ECDSA, IACR ePrint 2021/910): a design, not a standard, listed as one candidate way to realise holder key custody; no SECDSA back-end is part of any solution here
  - glTF Gaussian splats in OGC 3D Tiles 1.1; the SPZ compression extension of glTF is a draft
  - Twin scene passport 0.5 and twin reply 0.3: iLabs JSON Schemas, draft
  - Trial of an AI system inside a twin: iLabs trial contract 0.1, draft
- **SBBs** (parts of iLabs' open core with the working name TwinDrop; Apache-2.0; in development; its repository is not public yet, and nobody but its builder has run it):
  - iLabs Twin Question Service for AI agents (TwinDrop 0.8)
  - iLabs Scene Builder, Passport and Viewer (TwinDrop 0.8)
  - iLabs AI System Trial Runner (TwinDrop 0.8, scenario pack energy-mobility 0.3)

Two of the new specifications also bind building blocks of the WP6 extension. Signature algorithm agility binds the Verifiable Credential Issuance Service and the Credential Verification Service (Twin). Key attestation binds the Organisational Wallet, the Credential Holder Service (Twin) and the Verifiable Credential Issuance Service. So the CO₂ credential chain can be asked the same two questions as a mandate: with which algorithm is it signed, and how is the holder's key held.

What this extension does not claim: that the EDIC has adopted any of it, that an AI agent of another party has been tested, or that a wallet with a SECDSA back-end has been tried.

## How to regenerate

The models are generated from `catalogue/*.csv` with [ldt-archimate-mcp](https://gitlab.com/ilabs-technologies/ldt-archimate-mcp) (Apache-2.0). The pipeline is: catalogue → generator → exchange format → XSD → local rules → ITB validators.

```sh
export LDT_ARCHIMATE_MCP=/path/to/ldt-archimate-mcp   # clone, with its setup.sh run
cd "$LDT_ARCHIMATE_MCP"
cp /path/to/tooling/ldt_rules.sch rules/ldt_rules.sch            # the LDT-S01 adjustment, see tooling/ldt_rules.sch.diff
python3 -I /path/to/tooling/run_layer.py /path/to/catalogue/edic_catalogue_wp6_extension_v2_2.csv \
  wp6_extension_EDIC_LDT_RA_v2_2_20261212 "EDIC LDT Reference Architecture - WP6 extension"
python3 -I /path/to/tooling/split_validate.py out/wp6_extension_EDIC_LDT_RA_v2_2_20261212/wp6_extension_EDIC_LDT_RA_v2_2_20261212_exchange.xml
# the agent extension v2.3
python3 -I /path/to/tooling/run_layer.py /path/to/catalogue/edic_catalogue_agent_extension_v2_3.csv \
  agent_extension_EDIC_LDT_RA_v2_3_20261227 "EDIC LDT Reference Architecture - agent extension"
python3 -I /path/to/tooling/split_validate.py out/agent_extension_EDIC_LDT_RA_v2_3_20261227/agent_extension_EDIC_LDT_RA_v2_3_20261227_exchange.xml
```

## Status and licence

- **Status:** draft. Solution-building-block licences marked `[CHECK]` in the catalogue are still being confirmed with their owners. The agent extension is a proposal: its seven building blocks become part of the EDIC's architecture only if the EDIC takes them over.
- **Third-party content:** the models reproduce EIRA/eGovERA v7.0.0 elements from the European Commission (Interoperable Europe); those elements remain under the Commission's own terms.
- **Licence:** a licence for the iLabs contributions in this folder will be agreed together with the licence of this repository, which currently has none.
