from langgraph.graph import StateGraph
from typing import TypedDict

from agents.analyst import analyst_agent
from agents.insight import insight_agent
from agents.decision import decision_agent

class GraphState(TypedDict):
    query:str
    analysis:str
    insight:str
    decision:str

def build_graph():
    graph = StateGraph(GraphState)
    graph.add_node('analyst',analyst_agent)
    graph.add_node('insight', insight_agent)
    graph.add_node('decision',decision_agent)

    graph.set_entry_point('analyst')

    graph.add_edge('analyst', 'insight')
    graph.add_edge('insight','decision')
    graph.add_edge('decision','__end__')

    return graph.compile()

if __name__ == '__main__':
    app = build_graph()
    user_input = input('Enter your query:')

    result = app.invoke({
        'query':user_input
    })

    print("\n" + "="*60)
    print("📊 DATA ANALYSIS")
    print("="*60)
    print(result["analysis"])

    print("\n" + "="*60)
    print("🛠 TOOL USED:", result.get("tool_used"))
    print("📌 REASON:", result.get("tool_reason"))

    print("\n" + "="*60)
    print("🧠 INSIGHTS")
    print("="*60)
    print(result["insight"])

    print("\n" + "="*60)
    print("🚀 BUSINESS DECISION")
    print("="*60)
    print(result["decision"])