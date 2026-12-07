from src.state import AgentState
from src.llm import llm, llm_with_tools
from src.prompts import SYSTEM_PROMPT, FINAL_RESPONSE_PROMPT
from langchain_core.messages import SystemMessage
from langchain_core.messages import ToolMessage
from langgraph.prebuilt import ToolNode
from src.llm import tools
from langgraph.prebuilt import tools_condition
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import AIMessage



def call_model(state: AgentState):

    messages = state["messages"]

    # Si un outil vient d'être exécuté
    if isinstance(messages[-1], ToolMessage):

        # Ajouter les instructions de présentation
        final_messages = [
            SystemMessage(content=FINAL_RESPONSE_PROMPT)
        ] + messages

        # Générer la réponse finale
        response = llm.invoke(final_messages)

    # Sinon, sélectionner un outil
    else:
        user_request = messages[-1].content

        prompt = f"""

{SYSTEM_PROMPT}

User: {user_request}
Action:
"""
        # Maximum de trois tentatives
        for attempt in range(3):

            response = llm_with_tools.invoke(prompt)

            # Vérification de l'appel d'outil
            if response.tool_calls:
                break

            # Renforcement du prompt
            prompt += """
        You must generate a real tool call.
        Do not write the function call as plain text.
        """

        else:
            response = AIMessage(
                content="Impossible de sélectionner un outil après trois tentatives."
            )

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