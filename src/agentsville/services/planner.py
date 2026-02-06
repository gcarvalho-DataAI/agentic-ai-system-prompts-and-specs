from __future__ import annotations

import datetime as dt
from typing import Dict, List

from agentsville.models.travel_plan import (
    Activity,
    ActivityRecommendation,
    ItineraryDay,
    TravelPlan,
    Weather,
)
from agentsville.models.vacation_info import VacationInfo


_WEATHER_DATA: Dict[str, Dict[str, object]] = {
    "2025-06-10": {
        "temperature": 28,
        "temperature_unit": "celsius",
        "condition": "clear",
    },
    "2025-06-11": {
        "temperature": 22,
        "temperature_unit": "celsius",
        "condition": "rainy",
    },
    "2025-06-12": {
        "temperature": 24,
        "temperature_unit": "celsius",
        "condition": "cloudy",
    },
}


_ACTIVITIES: Dict[str, List[Dict[str, object]]] = {
    "2025-06-10": [
        {
            "activity_id": "event-0610-1",
            "name": "Sunrise Tennis Clinic",
            "start_time": "2025-06-10T09:00:00",
            "end_time": "2025-06-10T11:00:00",
            "location": "Riverside Courts",
            "description": "Outdoor tennis clinic with drills and friendly matches.",
            "price": 15,
            "related_interests": ["tennis", "fitness"],
        },
        {
            "activity_id": "event-0610-2",
            "name": "Tech Expo Showcase",
            "start_time": "2025-06-10T13:00:00",
            "end_time": "2025-06-10T15:00:00",
            "location": "Innovation Hall",
            "description": "Indoor expo featuring gadgets, demos, and talks.",
            "price": 20,
            "related_interests": ["technology"],
        },
        {
            "activity_id": "event-0610-3",
            "name": "Comedy Night Live",
            "start_time": "2025-06-10T19:00:00",
            "end_time": "2025-06-10T21:00:00",
            "location": "Laugh Factory",
            "description": "Indoor stand-up comedy with local performers.",
            "price": 15,
            "related_interests": ["comedy"],
        },
    ],
    "2025-06-11": [
        {
            "activity_id": "event-0611-1",
            "name": "Modern Art Museum Tour",
            "start_time": "2025-06-11T10:00:00",
            "end_time": "2025-06-11T12:00:00",
            "location": "AgentsVille Museum",
            "description": "Indoor guided tour through contemporary art galleries.",
            "price": 15,
            "related_interests": ["art"],
        },
        {
            "activity_id": "event-0611-2",
            "name": "Cooking Studio Workshop",
            "start_time": "2025-06-11T14:00:00",
            "end_time": "2025-06-11T16:00:00",
            "location": "Culinary Lab",
            "description": "Indoor hands-on cooking class with a local chef.",
            "price": 20,
            "related_interests": ["cooking"],
        },
        {
            "activity_id": "event-0611-3",
            "name": "Rainy Day Reading Salon",
            "start_time": "2025-06-11T17:00:00",
            "end_time": "2025-06-11T18:30:00",
            "location": "Story House",
            "description": "Cozy indoor reading session with curated short stories.",
            "price": 10,
            "related_interests": ["reading"],
        },
    ],
    "2025-06-12": [
        {
            "activity_id": "event-0612-1",
            "name": "Theatre Matinee",
            "start_time": "2025-06-12T11:00:00",
            "end_time": "2025-06-12T13:00:00",
            "location": "Grand Theatre",
            "description": "Indoor stage play with post-show discussion.",
            "price": 20,
            "related_interests": ["theatre"],
        },
        {
            "activity_id": "event-0612-2",
            "name": "Live Jazz Brunch",
            "start_time": "2025-06-12T10:00:00",
            "end_time": "2025-06-12T11:30:00",
            "location": "Blue Note Cafe",
            "description": "Indoor brunch with live jazz trio.",
            "price": 15,
            "related_interests": ["music"],
        },
        {
            "activity_id": "event-0612-3",
            "name": "City Photography Walk",
            "start_time": "2025-06-12T15:00:00",
            "end_time": "2025-06-12T17:00:00",
            "location": "Old Town",
            "description": "Outdoor walk to practice photography techniques.",
            "price": 10,
            "related_interests": ["photography"],
        },
    ],
}


def _is_compatible(description: str, weather_condition: str) -> bool:
    bad_weather = {"rainy", "thunderstorm", "storm", "snow"}
    desc = description.lower()
    if weather_condition.lower() in bad_weather and "outdoor" in desc:
        if "indoor" in desc and ("backup" in desc or "in case of rain" in desc or "move indoors" in desc):
            return True
        return False
    return True


def _date_range(start: dt.date, end: dt.date) -> List[dt.date]:
    days = []
    current = start
    while current <= end:
        days.append(current)
        current += dt.timedelta(days=1)
    return days


def generate_plan(vacation: VacationInfo, min_activities_per_day: int = 1) -> TravelPlan:
    total_cost = 0
    itinerary_days: List[ItineraryDay] = []

    uncovered_interests = set(
        interest
        for traveler in vacation.travelers
        for interest in traveler.interests
    )

    for day in _date_range(vacation.date_of_arrival, vacation.date_of_departure):
        day_str = day.isoformat()
        weather_raw = _WEATHER_DATA.get(day_str, {
            "temperature": 25,
            "temperature_unit": "celsius",
            "condition": "clear",
        })
        weather = Weather(**weather_raw)

        activities = _ACTIVITIES.get(day_str, [])
        compatible = [a for a in activities if _is_compatible(a.get("description", ""), weather.condition)]

        def score(act: Dict[str, object]) -> int:
            rel = set(act.get("related_interests", []))
            return len(rel & uncovered_interests)

        compatible.sort(key=score, reverse=True)

        selected: List[Dict[str, object]] = []
        for act in compatible:
            if score(act) > 0 or len(selected) < min_activities_per_day:
                if act not in selected:
                    selected.append(act)
                    uncovered_interests -= set(act.get("related_interests", []))
            if len(selected) >= min_activities_per_day:
                break

        for act in compatible:
            if len(selected) >= min_activities_per_day:
                break
            if act not in selected:
                selected.append(act)

        recommendations: List[ActivityRecommendation] = []
        for act in selected:
            activity = Activity(**act)
            total_cost += activity.price
            recommendations.append(
                ActivityRecommendation(
                    activity=activity,
                    reasons_for_recommendation=[
                        "Matches traveler interests.",
                        "Fits the weather forecast.",
                    ],
                )
            )

        itinerary_days.append(
            ItineraryDay(
                date=day,
                weather=weather,
                activity_recommendations=recommendations,
            )
        )

    return TravelPlan(
        city=vacation.destination,
        start_date=vacation.date_of_arrival,
        end_date=vacation.date_of_departure,
        total_cost=total_cost,
        itinerary_days=itinerary_days,
    )
