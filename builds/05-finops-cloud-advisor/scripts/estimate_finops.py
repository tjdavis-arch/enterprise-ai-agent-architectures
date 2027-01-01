import json
from pathlib import Path

REQUIRED_FIELDS = [
    "workload_name",
    "monthly_requests",
    "avg_payload_kb",
    "sla_target",
    "current_monthly_spend_usd",
]

def evaluate_workload(data: dict) -> dict:
    missing = [k for k in REQUIRED_FIELDS if k not in data or data[k] in (None, "")]
    if missing:
        return {
            "status": "ABSTAIN",
            "reason": "MISSING_REQUIRED_INPUTS",
            "missing_fields": missing,
        }

    spend = data["current_monthly_spend_usd"]
    requests = data["monthly_requests"]
    if not isinstance(spend, (int, float)) or spend <= 0 or not isinstance(requests, (int, float)) or requests <= 0:
        return {
            "status": "ABSTAIN",
            "reason": "INVALID_NUMERIC_BOUNDS",
            "details": "Spend and monthly_requests must be positive numbers.",
        }

    rightsizing_savings = spend * 0.18
    caching_savings = spend * 0.12
    projected_spend = round(spend - rightsizing_savings - caching_savings, 2)
    sla = str(data["sla_target"])

    return {
        "status": "RECOMMENDATION_READY",
        "workload": data["workload_name"],
        "requests": requests,
        "current_spend_usd": spend,
        "projected_spend_usd": projected_spend,
        "estimated_monthly_savings_usd": round(spend - projected_spend, 2),
        "guardrail_flag": "REVIEW_SLA_BEFORE_APPLY" if sla.startswith(("99.99", "99.999")) else "OK_FOR_STAGING_TEST",
    }

if __name__ == "__main__":
    fixture_path = Path(__file__).resolve().parent.parent / "fixtures" / "workload_sample.json"
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate_workload(payload), indent=2))