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
from src.llm import validate_request

def validation_node(state: AgentState):

    # Récupérer la demande utilisateur
    user_request = state["messages"][-1].content

    # Valider la demande avec le LLM
    result = validate_request(user_request)

    # Vérifier que le résultat est autorisé
    if result not in ("VALID", "AMBIGUOUS", "OUT_OF_SCOPE"):
        result = "VALIDATION_ERROR"

    # Mettre à jour l'état
    return {"validation": result}

def route_validation(state: AgentState):

    result = state["validation"]

    if result == "VALID":
        return "llm"

    elif result == "AMBIGUOUS":
        return "clarification"

    elif result == "OUT_OF_SCOPE":
        return "refusal"

    else:
        return "validation_error"

# Nœud de clarification
def clarification_node(state: AgentState):
    return {
        "messages": [
            AIMessage(
                content="Peux-tu préciser quels types de mails tu souhaites consulter ?"
            )
        ]
    }


# Nœud de refus
def refusal_node(state: AgentState):
    return {
        "messages": [
            AIMessage(
                content="Cette demande dépasse mes capacités. Je peux uniquement consulter et sélectionner des mails."
            )
        ]
    }


# Nœud d'erreur de validation
def validation_error_node(state: AgentState):
    return {
        "messages": [
            AIMessage(
                content="Impossible de valider ta demande. Peux-tu la reformuler ?"
            )
        ]
    }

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

# Déclaration des nœuds
workflow.add_node("validation", validation_node)
workflow.add_node("llm", call_model)
workflow.add_node("tools", tool_node)
workflow.add_node("clarification", clarification_node)
workflow.add_node("refusal", refusal_node)
workflow.add_node("validation_error", validation_error_node)

# Point d'entrée
workflow.add_edge(START, "validation")

# Routage après validation
workflow.add_conditional_edges(
    "validation",
    route_validation,
    {
        "llm": "llm",
        "clarification": "clarification",
        "refusal": "refusal",
        "validation_error": "validation_error"
    }
)

# Routage après interrogation du LLM
workflow.add_conditional_edges(
    "llm",
    tools_condition,
    {"tools": "tools", "__end__": END}
)

# Retour des résultats des outils
workflow.add_edge("tools", "llm")

# Fin des chemins alternatifs
workflow.add_edge("clarification", END)
workflow.add_edge("refusal", END)
workflow.add_edge("validation_error", END)

# Compilation du graphe
graph = workflow.compile()