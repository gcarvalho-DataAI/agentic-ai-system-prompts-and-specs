from __future__ import annotations

import json
import subprocess


def test_cli_plan_outputs_json():
    result = subprocess.run(
        ["uv", "run", "agentsville", "plan", "--input", "data/vacation_info.json"],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout)
    assert "city" in payload
    assert "itinerary_days" in payload
