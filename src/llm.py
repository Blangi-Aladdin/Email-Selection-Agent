import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from src.tools import load_emails, get_unread_emails


# Charger les variables d'environnement
load_dotenv()

# Configurer le LLM
llm = ChatOllama(
    model=os.getenv("LLM_MODEL"),
    temperature=float(os.getenv("LLM_TEMPERATURE"))
)
# Liste des outils disponibles
tools = [load_emails, get_unread_emails]

# Association des outils au LLM
llm_with_tools = llm.bind_tools(tools)
# Fonction d'interrogation du LLM
def ask_llm(prompt: str) -> str:
    response = llm.invoke(prompt)
    return response.content