from __future__ import annotations

from agentsville.services.data import load_vacation_info
from agentsville.services.planner import generate_plan


def test_generate_plan_outputs_valid_travel_plan(tmp_path):
    vacation_info = load_vacation_info("data/vacation_info.json")
    plan = generate_plan(vacation_info, min_activities_per_day=1)

    assert plan.city == vacation_info.destination
    assert plan.start_date == vacation_info.date_of_arrival
    assert plan.end_date == vacation_info.date_of_departure
    assert plan.total_cost > 0
    assert len(plan.itinerary_days) > 0

    for day in plan.itinerary_days:
        assert len(day.activity_recommendations) >= 1
