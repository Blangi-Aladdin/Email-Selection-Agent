from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


# Définition de l'état de l'agent
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]