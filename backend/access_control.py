from auth.permissions import has_permission

def authorize(user, permission):
    role = user.get("role", "reader")
    return has_permission(role, permission)

def visible_records(user, records):
    if authorize(user, "read"):
        return list(records)
    return []
