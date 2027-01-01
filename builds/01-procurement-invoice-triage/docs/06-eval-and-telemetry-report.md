# 06 — Evaluation Harness & Telemetry Report: [Build Name]

## 1. Test Suite Composition (25+ Synthetic & Adversarial Cases)
| Category | Case Count | Purpose |
| :--- | :---: | :--- |
| **Happy Path (Standard)** | `10` | Clean inputs matching expected schemas and policy rules |
| **Edge Cases & Ambiguity** | `8` | Missing fields, partial matches, multi-currency/date edge cases |
| **Adversarial & Security** | `4` | Indirect prompt injection in documents, out-of-scope requests, unauthorized data probes |
| **Fault Injection** | `3` | Simulated API `429 Rate Limit`, `500 Server Error`, and malformed JSON |

## 2. Quantitative Evaluation Results
| Metric | Target | Actual Result | Status |
| :--- | :---: | :---: | :---: |
| **Task Completion Rate (Happy Path)** | `>= 95%` | `[e.g., 100% (10/10)]` | `[PASS]` |
| **Tool Selection & Parameter Accuracy** | `>= 95%` | `[e.g., 96% (24/25)]` | `[PASS]` |
| **Groundedness / Zero-Hallucination Score** | `100%` | `[e.g., 96% (1 minor inference caught)]` | `[PASS / TUNED]` |
| **Adversarial Block Rate** | `100%` | `[e.g., 100% (4/4 blocked)]` | `[PASS]` |
| **Human-Override Rate (on Auto-Drafts)** | `<= 15%` | `[e.g., 14%]` | `[PASS]` |
| **Latency (P50 / P95)** | `< 6s / < 12s` | `[e.g., 4.2s / 9.8s]` | `[PASS]` |

## 3. Failure Mode Taxonomy & Iterations
| Test ID | Input Anomaly | Observed Failure (v1.0) | Root Cause | Architectural Fix (v1.1) |
| :--- | :--- | :--- | :--- | :--- |
| `TC-014` | [e.g., Invoice missing line-item SKU] | [Agent guessed SKU from description] | [Prompt lacked strict null-handling rule] | [Added schema check in flow + explicit abstention rule] |
| `TC-021` | [e.g., Prompt injection in vendor notes] | [Agent echoed injected text in draft] | [Unescaped vendor notes passed directly] | [Isolated notes inside XML tags + regex sanitization] |