## Architecture Methodology & Sandbox Note

This repository documents enterprise AI agent architectures using a **7-step Architect Dossier** (`01`–`07`) plus a machine-readable `metadata.json` manifest per build.

- **Vendor-Neutral Portability:** Dossiers separate orchestration patterns, HITL approval boundaries, security/DLP controls, evaluation harnesses, and FinOps unit economics from any single vendor UI.
- **Build #01 Status (Reference Architecture):** *Multi-Agent Procurement & Invoice Exception Triage* is scaffolded as a reference specification (originally scoped for Microsoft Copilot Studio). Because a personal account cannot provision a Copilot Studio trial tenant, Build #01 is presented without live-tenant screenshots; its ALM, idempotency, and governance contracts remain the baseline.
- **Builds #02–#05 Direction:** Prioritized toward reproducible local/open orchestration, mocked APIs, deterministic schema checks, and replayable evaluation artifacts over paid sandbox licenses.