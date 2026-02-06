from __future__ import annotations

import json
from pathlib import Path

from agentsville.models.vacation_info import VacationInfo


def load_vacation_info(path: str | Path) -> VacationInfo:
    data_path = Path(path)
    payload = json.loads(data_path.read_text())
    return VacationInfo.model_validate(payload)
