from src.state import AgentState
from src.llm import llm, llm_with_tools
from src.prompts import SYSTEM_PROMPT
from langchain_core.messages import ToolMessage
from langgraph.prebuilt import ToolNode
from src.llm import tools
from langgraph.prebuilt import tools_condition
from langgraph.graph import StateGraph, START, END

def call_model(state: AgentState):

    messages = state["messages"]

    # Si un outil vient d'être exécuté
    if isinstance(messages[-1], ToolMessage):
        response = llm.invoke(messages)

    # Sinon, sélectionner un outil
    else:
        user_request = messages[-1].content

        prompt = f"""

{SYSTEM_PROMPT}

User: {user_request}
Action:
"""
        response = llm_with_tools.invoke(prompt)

    # Retourner la réponse au State
    return {"messages": [response]}

# Création du nœud d'exécution des outils
tool_node = ToolNode(tools)

# Création du graphe
workflow = StateGraph(AgentState)

# Ajout des nœuds
workflow.add_node("llm", call_model)
workflow.add_node("tools", tool_node)

# Définition du point de départ
workflow.add_edge(START, "llm")

# Routage conditionnel
workflow.add_conditional_edges(
    "llm",
    tools_condition,
    {"tools": "tools", "__end__": END}
)

# Retour vers le LLM après exécution de l'outil
workflow.add_edge("tools", "llm")

# Compilation du graphe
graph = workflow.compile()