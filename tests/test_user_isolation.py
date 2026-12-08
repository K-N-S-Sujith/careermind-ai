from fastapi.testclient import TestClient

from api.dependencies import get_memory_manager
from api.routes import app
from memory.long_term import LongTermMemory
from memory.memory_manager import MemoryManager
from memory.short_term import ShortTermMemory


def test_user_profile_isolation(tmp_path):
    test_memory = MemoryManager(
        short_term=ShortTermMemory(),
        long_term=LongTermMemory(db_path=str(tmp_path / "iso.db")),
    )
    app.dependency_overrides[get_memory_manager] = lambda: test_memory

    client = TestClient(app)

    create_res = client.post(
        "/profile",
        headers={"X-User-Id": "sujith"},
        json={"user_id": "sujith", "name": "Sujith", "skills": ["Python"]},
    )
    assert create_res.status_code == 200

    # Different user cannot access sujith's profile
    forbidden_res = client.get(
        "/profile/sujith",
        headers={"X-User-Id": "other-user"},
    )
    assert forbidden_res.status_code == 403

    # Same user can access their own profile
    allowed_res = client.get(
        "/profile/sujith",
        headers={"X-User-Id": "sujith"},
    )
    assert allowed_res.status_code == 200
    assert allowed_res.json()["name"] == "Sujith"

    app.dependency_overrides.clear()
