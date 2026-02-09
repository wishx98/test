from pathlib import Path

from agent.router import SkillRouter


def test_router_selects_skill():
    router = SkillRouter(Path("skills"))
    matches = router.select("需要iaas sandbox")
    assert any(skill["name"] == "iaas_sandbox_provision" for skill in matches)
