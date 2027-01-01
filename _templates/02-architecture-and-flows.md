# 02 — System Architecture & Orchestration Flows: [Build Name]

## 1. Architectural Pattern & Design Rationale
- **Pattern Used:** [e.g., Supervisor Orchestrator + 3 Domain Specialist Sub-Agents]
- **Why This Platform/Pattern:** [Explain why Copilot Studio / Google ADK was chosen, why deterministic flows wrap write actions, and how context window bloat is avoided.]

## 2. System Context & Container Diagram (C4 Level 1–2)
```mermaid
flowchart LR
    User[Operations Specialist / Trigger Event] --> Channel[Teams / Adaptive Card / Webhook]
    Channel --> Orch[Supervisor Orchestrator Agent]
    
    subgraph Agentic Layer
        Orch --> SubA[Sub-Agent 1: Retrieval & Grounding]
        Orch --> SubB[Sub-Agent 2: Policy & Variance Engine]
        Orch --> SubC[Sub-Agent 3: Communication Drafter]
    end
    
    subgraph Deterministic & Data Layer
        SubA --> SP[(SharePoint / Knowledge Base)]
        SubB --> Flow[Power Automate Deterministic Flow]
        Flow --> MockAPI[Mock ERP / CRM REST API]
        Orch --> DV[(Dataverse Audit & State Store)]
    end
```

## 3. Agent & Sub-Agent Topology
| Component | Role & Responsibility | Grounding / Tools Attached | Model / Orchestration Mode |
| :--- | :--- | :--- | :--- |
| **Supervisor Agent** | Intent routing, state tracking, synthesis, HITL handoff | Sub-agents + Dataverse logger | Generative Orchestration |
| **Sub-Agent 1** | [e.g., Contract & PO Lookup] | [SharePoint RAG connector] | Grounded Q&A |
| **Sub-Agent 2** | [e.g., ERP Line-Item Validator] | [Power Automate `Get_ERP_Record`] | Tool-calling / Strict JSON |
| **Sub-Agent 3** | [e.g., Vendor Notice Composer] | [Email template guidelines] | Constrained generation |

## 4. Core Sequence Diagrams

### Flow A: Happy Path (Auto-Validated Resolution)
```mermaid
sequenceDiagram
    autonumber
    actor Trigger as Incoming Event
    participant Orch as Supervisor Agent
    participant RAG as Retrieval Sub-Agent
    participant Flow as Deterministic Flow
    participant ERP as Mock ERP API
    participant Log as Dataverse Audit

    Trigger->>Orch: Submit payload (CorrelationID: TX-1001)
    Orch->>RAG: Fetch matching contract/policy rules
    RAG-->>Orch: Policy clauses + tolerance thresholds
    Orch->>Flow: Validate record (TX-1001)
    Flow->>ERP: GET /records/TX-1001
    ERP-->>Flow: 200 OK (Matched JSON)
    Flow-->>Orch: ValidationPassed = true
    Orch->>Log: Write audit record + credit estimate
    Orch-->>Trigger: Resolution summary + audit ID
```

### Flow B: Edge Case & Exception Paths
- **Missing / Malformed Input Data:** [Schema validation catches missing fields before burning orchestration turns and routes back to requester.]
- **External API Timeout / 5xx Error:** [Exponential backoff, circuit-breaker threshold, and graceful fallback to manual triage queue.]
- **Low Confidence / Policy Conflict:** [Conflicting data triggers an Adaptive Card escalation with full context attached.]