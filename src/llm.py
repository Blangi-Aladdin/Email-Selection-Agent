import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

# Charger les variables d'environnement
load_dotenv()

# Configurer le LLM
llm = ChatOllama(
    model=os.getenv("LLM_MODEL"),
    temperature=float(os.getenv("LLM_TEMPERATURE"))
)

# Fonction d'interrogation du LLM
def ask_llm(prompt: str) -> str:
    response = llm.invoke(prompt)
    return response.content