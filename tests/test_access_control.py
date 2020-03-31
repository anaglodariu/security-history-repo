from backend.access_control import authorize

def test_authorize_uses_user_role():
    assert authorize({"role": "admin"}, "manage")

def test_unknown_role_is_denied():
    assert not authorize({"role": "unknown"}, "manage")
