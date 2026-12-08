from memory.career_preferences import CareerPreferences
from memory.long_term import LongTermMemory
from memory.user_profile import UserProfile


def test_long_term_memory_persistence(tmp_path):
    db_file = str(tmp_path / "memory.db")
    mem = LongTermMemory(db_path=db_file)

    profile = UserProfile(
        user_id="sujith",
        name="Sujith",
        target_roles=["Backend Engineer"],
        skills=["Python", "Spring Boot"],
    )
    prefs = CareerPreferences(
        user_id="sujith",
        preferred_locations=["Bengaluru", "Remote"],
        remote_only=True,
    )

    mem.save_profile(profile)
    mem.save_preferences(prefs)
    mem.log_interaction("sujith", "user", "What jobs fit my skills?")

    reloaded = LongTermMemory(db_path=db_file)
    assert reloaded.get_profile("sujith").name == "Sujith"
    assert reloaded.get_preferences("sujith").remote_only is True
    assert len(reloaded.get_interactions("sujith")) == 1
