# AgentsVille Trip Planner

A travel-planning system that generates structured itineraries from traveler preferences, weather, and activities. This repository is organized as a product-style codebase with clear modules, CLI entrypoints, and documentation.

## Quickstart

```bash
uv venv --python 3.12
uv sync
```

Run the CLI:

```bash
uv run agentsville validate --input data/vacation_info.json
uv run agentsville schema
uv run agentsville plan --input data/vacation_info.json
```

## Project Layout

- `src/agentsville/`: application package
- `data/`: input examples
- `docs/`: product documentation

## Documentation

See `docs/README.md`.
