# 04 — Security, Privacy & AI Governance Controls: [Build Name]

**Alignment Frameworks:** NIST AI RMF (Govern, Map, Measure, Manage) | Microsoft CAF / Google Cloud Security Best Practices

## 1. Data Classification & Boundary Controls
- **Data Sensitivity Level:** [Public / Internal / Confidential / Restricted PII]
- **Data Flow & Retention Posture:**
  - Zero-training guarantee verified on model endpoints.
  - Sensitive fields (e.g., SSN, bank routing, API tokens) masked/stripped prior to LLM context injection.
  - Audit transcripts retained in Dataverse/BigQuery for `[e.g., 90 days]` with role-restricted read access.

## 2. Data Loss Prevention (DLP) & Connector Isolation
- **Environment DLP Policy:** `[e.g., Agent-Sandbox-DLP-v1]`
- **Business Data Group (Allowed):** Dataverse, SharePoint, Office 365 Outlook, Microsoft Teams, Custom Approved ERP Connector.
- **Blocked Group:** Consumer social connectors, unapproved HTTP endpoints, personal cloud storage.
- **Cross-Group Connector Mixing:** Explicitly disabled to prevent exfiltration from internal stores to external webhooks.

## 3. Identity, RBAC & Least Privilege
- **Authentication Mode:** Entra ID / OAuth 2.0 (User-delegated for read actions; dedicated Service Principal for background logging).
- **Least-Privilege Scopes:** [List exact API scopes—e.g., `Records.Read`, `Approvals.Create`—explicitly excluding `Records.Delete` or admin scopes.]

## 4. Threat Model & Adversarial Mitigations
| Threat Vector | Concrete Risk in This Scenario | Implemented Control |
| :--- | :--- | :--- |
| **Indirect Prompt Injection** | Malicious instructions embedded inside a vendor PDF or ticket body. | Untrusted document text wrapped in XML delimiters; system instructions forbid executing directives from data payloads; deterministic flow enforces hard dollar caps. |
| **Duplicate Mutation / Replay** | Network timeout causes agent to re-trigger a write action twice. | Mandatory `CorrelationID` idempotency check in target flow before execution. |
| **Privilege Escalation** | Unauthorized user queries restricted HR/financial records via the agent. | User-context pass-through permissions enforced at the SharePoint/Dataverse layer. |