from auth.permissions import has_permission

def test_reader_can_read():
    assert has_permission("reader", "read")

def test_reader_cannot_manage():
    assert not has_permission("reader", "manage")
