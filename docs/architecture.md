# Arquitetura

## Componentes
- **Models**: Pydantic para entrada (`VacationInfo`) e saida (`TravelPlan`).
- **Prompts**: definem papel, tarefa, formato e contexto para agentes.
- **Tools**: funcoes utilitarias para atividades, clima, avaliacoes e calculadora.
- **Agents**: ItineraryAgent e ItineraryRevisionAgent (ReAct).

## Fluxo
1. Carregar `VacationInfo`.
2. Buscar dados de clima e atividades (mockados).
3. Gerar um `TravelPlan` via ItineraryAgent.
4. Avaliar criterios (datas, custo, interesses, compatibilidade clima).
5. Revisar com ItineraryRevisionAgent (ReAct) ate passar nos evals.

## Interfaces
- `agentsville validate`: valida entrada JSON.
- `agentsville schema`: imprime schema de saida.
