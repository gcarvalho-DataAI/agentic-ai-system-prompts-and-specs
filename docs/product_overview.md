# Product Overview

## Vision
AgentsVille Trip Planner is an intelligent trip-planning system that generates structured, day-by-day itineraries from traveler preferences, weather, and available activities.

## Scope
- Accepts structured input via `VacationInfo`.
- Produces a validated `TravelPlan` object.
- Supports itinerary revision with a ReAct loop and evals.

## Inputs
- Destination
- Dates (arrival, departure)
- Traveler profiles (age, interests)
- Budget

## Outputs
- JSON-serializable itinerary by day
- Activities with reasons and cost totals

## Data Sources
Currently uses mocked weather and activities data to simulate external providers.
