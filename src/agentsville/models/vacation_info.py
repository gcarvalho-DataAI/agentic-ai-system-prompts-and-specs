from __future__ import annotations

import datetime
from typing import List, Literal

from pydantic import BaseModel

Interest = Literal[
    "art",
    "cooking",
    "comedy",
    "dancing",
    "fitness",
    "gardening",
    "hiking",
    "movies",
    "music",
    "photography",
    "reading",
    "sports",
    "technology",
    "theatre",
    "tennis",
    "writing",
]


class Traveler(BaseModel):
    """A traveler with a name, age, and list of interests."""

    name: str
    age: int
    interests: List[Interest]


class VacationInfo(BaseModel):
    """Vacation information including travelers, destination, dates, and budget."""

    travelers: List[Traveler]
    destination: str
    date_of_arrival: datetime.date
    date_of_departure: datetime.date
    budget: int
