from memory.skill_memory import SkillMemory


def test_unknown_robot_does_not_inherit_global_skill_history():
    memory = SkillMemory()
    memory.update_skill_statistics(
        {"robot": "alpha", "skill": "inspect", "success": True, "cost_time": 4.0}
    )

    assert memory.get_skill_reliability("inspect", robot_id="bravo") == {
        "skill_name": "inspect",
        "success_rate": -1.0,
        "average_cost_time": 0.0,
        "total_executions": 0,
        "last_updated": None,
    }


def test_robot_skill_history_is_distinct_from_global_and_missing_history():
    memory = SkillMemory()
    memory.update_skill_statistics(
        {"robot": "alpha", "skill": "inspect", "success": True, "cost_time": 4.0}
    )
    memory.update_skill_statistics(
        {"robot": "bravo", "skill": "inspect", "success": False, "cost_time": 2.0}
    )

    assert memory.get_skill_reliability("inspect", "alpha")["success_rate"] == 1.0
    assert memory.get_skill_reliability("inspect", "bravo")["success_rate"] == 0.0
    assert memory.get_skill_reliability("survey", "bravo")["success_rate"] == -1.0
    overall = memory.get_skill_reliability("inspect")
    assert overall["total_executions"] == 2
    assert overall["success_rate"] == 0.5
    assert overall["average_cost_time"] == 3.0
