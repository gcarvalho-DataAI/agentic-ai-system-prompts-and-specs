# Checklist de Requisitos

## Prompts
- `ITINERARY_AGENT_SYSTEM_PROMPT`
- Papel de planejador de viagens definido.
- Cadeia de raciocinio para plano dia a dia.
- Formato JSON conforme `TravelPlan`.
- Contexto com `VacationInfo`, clima e atividades.

- `ACTIVITY_AND_WEATHER_ARE_COMPATIBLE_SYSTEM_PROMPT`
- Papel e tarefa claros.
- Formato de saida exato.
- Exemplos relevantes.

- `ITINERARY_REVISION_AGENT_SYSTEM_PROMPT`
- Papel e tarefa claros.
- Ciclo THINK-ACT-OBSERVE explicito.
- Lista de ferramentas e parametros.
- Formato de ACTION com JSON.
- `run_evals_tool` antes de `final_answer_tool`.

## Modelos
- `VacationInfo` conforme estrutura do enunciado.
- Datas usadas para buscar clima e atividades.
- `TravelPlan` schema incluida em pelo menos um prompt.

## Tools
- Docstring do `get_activities_by_date_tool` com parametros e formatos.
