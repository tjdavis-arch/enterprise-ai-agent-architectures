# 01 — Business Case & ROI Baseline: [Build Name]

**Build ID:** `01` | **Primary Stack:** [e.g., Microsoft Copilot Studio, Power Automate, Dataverse]  
**Autonomy Risk Tier:** [Low / Medium / High] | **Status:** [Draft / Sandboxed / Validated]

## 1. Executive Problem Statement
- **Target Process:** [Describe the manual business workflow and operational bottleneck.]
- **Pain Points:** [e.g., High manual triage time, SLA breaches, inconsistent exception handling, rework.]
- **Strategic Objective:** [Quantified goal—e.g., reduce cycle time by 65% while maintaining strict human approval on financial mutations.]

## 2. Current-State Baseline Metrics (Pre-Automation)
| Metric | Baseline Value | Source / Assumption Basis |
| :--- | :--- | :--- |
| Monthly Transaction Volume | `[e.g., 1,200 cases/mo]` | [Industry benchmark / synthetic baseline] |
| Average Handle Time (AHT) | `[e.g., 18 mins/case]` | [Time-motion estimate] |
| Fully Loaded Labor Rate | `[e.g., $48.00/hr]` | [Operations specialist blended rate] |
| Baseline Error / Rework Rate | `[e.g., 12%]` | [Manual entry / policy misinterpretation] |
| Rework Cost per Error | `[e.g., $35.00]` | [Supervisor escalation + correction time] |
| **Current Monthly Run Cost** | **`$[Calculated]`** | `(Volume * AHT/60 * Rate) + (Volume * Error% * Rework)` |

## 3. Scope Boundaries & Autonomy Matrix
| Action Category | Agent Authority | Human-in-the-Loop (HITL) Rule |
| :--- | :--- | :--- |
| **Read & Classify** (Retrieve PO, match fields) | Full Autonomy | None required |
| **Draft & Stage** (Prepare dispute email / ticket) | Autonomous Draft | Queued for 1-click review if variance > `$500` |
| **Commit & Mutate** (Approve payment / alter ERP) | **Prohibited** | Mandatory manager sign-off via Adaptive Card |

## 4. Target ROI & Payback Forecast (Pre-Build)
- **Projected Straight-Through Processing (STP) Rate:** `[e.g., 75%]`
- **Projected Human Review Time on Escalations:** `[e.g., 5 mins/case on 25% of volume]`
- **Estimated Monthly AI & Infrastructure Run Cost:** `$[e.g., $210/mo]`
- **Estimated Implementation Effort:** `[e.g., 40 architect/builder hours]`
- **Projected Net Monthly Savings:** `$[Calculated]`
- **Projected Payback Period:** `[e.g., 1.8 months]`