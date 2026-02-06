from __future__ import annotations

import argparse
import json
from pathlib import Path

from agentsville.models.travel_plan import TravelPlan
from agentsville.services.data import load_vacation_info
from agentsville.services.planner import generate_plan


def _cmd_validate(args: argparse.Namespace) -> int:
    vacation_info = load_vacation_info(args.input)
    print("VacationInfo validado:")
    print(vacation_info.model_dump())
    return 0


def _cmd_schema(_: argparse.Namespace) -> int:
    schema = TravelPlan.model_json_schema()
    print(json.dumps(schema, indent=2, ensure_ascii=False))
    return 0


def _cmd_plan(args: argparse.Namespace) -> int:
    vacation_info = load_vacation_info(args.input)
    travel_plan = generate_plan(vacation_info, min_activities_per_day=args.min_per_day)
    output = travel_plan.model_dump_json(indent=2)
    if args.output:
        Path(args.output).write_text(output)
    else:
        print(output)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agentsville", description="AgentsVille Trip Planner CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="Valida VacationInfo a partir de JSON")
    validate.add_argument("--input", default=str(Path("data") / "vacation_info.json"))
    validate.set_defaults(func=_cmd_validate)

    schema = sub.add_parser("schema", help="Imprime schema do TravelPlan")
    schema.set_defaults(func=_cmd_schema)

    plan = sub.add_parser("plan", help="Gera um TravelPlan com dados mockados")
    plan.add_argument("--input", default=str(Path("data") / "vacation_info.json"))
    plan.add_argument("--output", help="Caminho para salvar o JSON gerado")
    plan.add_argument("--min-per-day", type=int, default=1, help="Minimo de atividades por dia")
    plan.set_defaults(func=_cmd_plan)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
