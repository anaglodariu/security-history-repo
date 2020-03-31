def audit_event(actor, action, resource):
    return {
        "actor": str(actor),
        "action": str(action),
        "resource": str(resource),
    }

def summarize_events(events):
    return {"count": len(events), "actions": sorted({e["action"] for e in events})}
