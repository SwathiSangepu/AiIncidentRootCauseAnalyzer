from rag import search_context
def search_logs(logs):
    return [log for log in logs if "ERROR" in log]

def metric_agent(state):
    metrics = {
        "cpu_usage": 92,
        "memory_usage": 81
    }
    anomaly = "No anomaly detected"
    if metrics["cpu_usage"] > 90:

        anomaly = "High CPU anomaly detected"
    return {
        "metrics": metrics,
        "anomaly": anomaly
    }

def fetch_alerts():
    return [
        "High latency alert",
        "Redis timeout alert"
    ]

def log_agent(state):
    logs = state["logs"]
    errors = []
    for log in logs:
        if "ERROR" in log:
            errors.append(log)
    return {
        "log_analysis": errors
    }

def root_cause_agent(state):

    analysis = state["log_analysis"]
    if any("Redis" in log for log in analysis):
        root_cause = "Redis timeout issue"
    elif any("DB" in log for log in analysis):
        root_cause = "Database connection issue"
    elif any("Kafka" in log for log in analysis):
        root_cause = "Kafka broker failure"
    else:
        root_cause = "Unknown infrastructure issue"
    context = search_context(root_cause)
    return {
        "root_cause": root_cause,
        "rag_context": context
    }

def summary_agent(state):
    summary = f"""
Incident Summary

Root Cause:
{state['root_cause']}

Context Retrieved:
{state['rag_context']}

Recommended Action:
Restart affected infrastructure service

Human Approval Required:
Pending SRE Team Validation
"""

    return {
        "summary": summary
    }