ROLE_PERMISSIONS = {
    "reader": ("read",),
    "editor": ("read", "write"),
    "admin": ("read", "write", "manage"),
}

def has_permission(role, permission):
    return permission in ROLE_PERMISSIONS.get(role, ())
