# 05 — Day-2 Operations & SRE Runbook: [Build Name]

## 1. Deployment & Sandbox Reproduction Guide
1. **Prerequisites:** [Trial tenant access, Postman/Mockoon running, Power Platform CLI installed.]
2. **Import Solution:** Import `solution/[BuildName]_managed.zip` into target environment.
3. **Bind Connections & Env Vars:** Map Dataverse, Teams, and HTTP connectors; populate `env_MockApiBaseUrl`.
4. **Seed Synthetic Data:** Load `shared-infrastructure/synthetic-datasets/[dataset].json` into mock server.
5. **Smoke Verification:** Run test payload `TC-001` and confirm `200 OK` + Dataverse audit row creation.

## 2. Monitoring, Alerting & Telemetry Signals
| Signal | Target Threshold | Alert Trigger | Owner Action |
| :--- | :--- | :--- | :--- |
| End-to-End Latency (P95) | `< 12 seconds` | `> 20 seconds` for 5 consecutive runs | Check connector throttling / model latency |
| Tool / Connector Error Rate | `< 1.0%` | `> 5.0%` over 15 minutes | Inspect Mock API / downstream health |
| Human Escalation Rate | `15% – 25%` | `> 40%` daily average | Audit input data drift or RAG index staleness |
| Daily Credit / Token Burn | `< $15/day` | `> 120%` of daily budget cap | Inspect for retry loops or unusually large payloads |

## 3. Incident Response & Kill-Switch Procedure
- **Severity 1 (Hallucinated Policy / Bad External Drafts / Runaway Loop):**
  1. **Immediate Containment (< 2 mins):** Disable the parent Power Automate trigger flow / unpublish channel endpoint in Copilot Studio (or scale Cloud Run revision to `0`).
  2. **Queue Reroute:** Flip `env_MaintenanceBypass = true` so incoming items route directly to the legacy manual operations inbox.
  3. **Forensics:** Pull `CorrelationID` traces from Copilot Studio Activity Map and Dataverse `ai_auditlogs`.
  4. **Recovery:** Patch prompt/flow in `Dev`, re-run full 25-case regression suite, and promote via ALM pipeline.