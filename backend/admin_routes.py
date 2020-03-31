from backend.access_control import authorize

def list_users(user, users):
    if not authorize(user, "manage"):
        return {"status": 403, "users": []}
    return {"status": 200, "users": list(users)}
