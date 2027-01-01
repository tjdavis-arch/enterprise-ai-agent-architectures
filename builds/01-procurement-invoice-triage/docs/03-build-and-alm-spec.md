# 03 — Build Configuration & ALM Specification: [Build Name]

## 1. Agent Instruction Architecture (Prompt Engineering)
- **System Persona & Boundaries:** [Summarize core directives, tone, and explicit refusal boundaries.]
- **Anti-Hallucination Constraints:** [e.g., "Never infer missing PO numbers; return `STATUS: MISSING_FIELD` if absent from tool payload."]
- **Prompt Version History:**
  - `v1.0`: Initial baseline instructions.
  - `v1.1`: [Refinement made after adversarial testing.]

## 2. Tool & Connector Inventory
| Tool / Flow Name | Type | Method & Endpoint | Idempotency Strategy | Timeout / Retry |
| :--- | :--- | :--- | :--- | :--- |
| `Get_Record_Details` | Power Automate Flow | `GET /api/v1/records/{id}` | Read-only (inherently idempotent) | 3 retries, exponential |
| `Stage_Approval_Card` | Teams Connector | Adaptive Card v1.5 | Keyed on `CorrelationID` | 24h expiry escalation |
| `Post_Audit_Entry` | Dataverse Action | `CreateRow (ai_auditlogs)` | Upsert via `CorrelationID` | 3 retries, linear |

## 3. Knowledge Grounding & Chunking Strategy
- **Data Sources:** [List document types, file count, and update cadence.]
- **Chunking & Metadata Hygiene:** [How documents were structured—headings, tables converted to clean Markdown/text, metadata tags applied.]

## 4. Application Lifecycle Management (ALM) & CI/CD
- **Environment Topology:** `Developer Sandbox` -> `Test / QA` -> `Production (Simulated)`
- **Environment Variables Externalized:**
  - `env_MockApiBaseUrl`
  - `env_ApprovalChannelId`
  - `env_VarianceThresholdUsd`
- **Pipeline Steps (`azure-pipelines.yml` / GitHub Actions):**
  1. Export unmanaged solution from `Dev` via `pac solution export`.
  2. Unpack solution XML/JSON via `pac solution unpack` and commit diff to Git.
  3. Pack as **Managed Solution** and deploy to `Test` with deployment settings JSON.
  4. Execute automated smoke test suite against `Test` endpoints.