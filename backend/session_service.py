def session_options(policy):
    return {
        "secure": bool(policy.get("secure", True)),
        "http_only": bool(policy.get("http_only", True)),
        "same_site": policy.get("same_site", "Lax"),
    }
