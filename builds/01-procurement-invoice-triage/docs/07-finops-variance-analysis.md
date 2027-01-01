# 07 — FinOps Unit Economics & ROI Variance: [Build Name]

## 1. Consumption Telemetry (Per 100 Simulated Transactions)
| Resource Component | Projected / Tx | Actual / Tx | Unit Rate | Actual Cost / 100 Tx |
| :--- | :---: | :---: | :---: | :---: |
| Generative Orchestration & Reasoning | `[e.g., 12 credits]` | `[e.g., 15 credits]` | `$[rate]` | `$[amount]` |
| Knowledge Grounding / RAG Queries | `[e.g., 4 credits]` | `[e.g., 6 credits]` | `$[rate]` | `$[amount]` |
| Deterministic Flows / API Connectors | `[e.g., 3 runs]` | `[e.g., 3.2 runs]` | `$[rate]` | `$[amount]` |
| Retry / Exception Overhead (+%) | `[e.g., 5%]` | `[e.g., 11%]` | — | `$[amount]` |
| **Total Compute / License Cost** | **`$[Proj]`** | **`$[Actual]`** | — | **`$[Total]`** |

## 2. True Blended Unit Cost (AI + Residual Human Labor)
- **Auto-Resolved Transactions (`[e.g., 72%]`):** `$[AI Cost]` per tx + `$0.00` labor = **`$[Total]`**
- **Human-Escalated Transactions (`[e.g., 28%]`):** `$[AI Cost]` per tx + `$[e.g., 4 mins @ $48/hr = $3.20]` labor = **`$[Total]`**
- **Blended Cost per Transaction:** **`$[Weighted Avg]`** (vs. **`$[Baseline Manual Cost]`** pre-automation)

## 3. Baseline vs. Actual ROI Reconciliation
| Financial Metric | Original Forecast (Doc 01) | Post-Test Actuals | Variance |
| :--- | :---: | :---: | :---: |
| Straight-Through Automation Rate | `[e.g., 75%]` | `[e.g., 72%]` | `-3%` |
| Monthly AI + Infra Run Cost (`1,200 tx`) | `$[e.g., $210]` | `$[e.g., $264]` | `+$54 (+25.7%)` |
| Net Monthly Operational Savings | `$[e.g., $14,800]` | `$[e.g., $14,120]` | `-$680 (-4.6%)` |
| Realized Payback Period | `[e.g., 1.8 mos]` | `[e.g., 1.9 mos]` | `+0.1 mos` |

## 4. Architect's Variance Commentary & Optimization Levers
- **Why Actuals Varied from Forecast:** [e.g., Multi-turn clarification loops on ambiguous invoices consumed 25% more Copilot Credits than estimated.]
- **Next-Phase Cost Optimization:** [e.g., Move deterministic field-validation rules out of the LLM prompt and into Power Automate expressions to cut credit burn by ~30%.]