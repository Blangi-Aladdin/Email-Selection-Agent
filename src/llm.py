import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from src.tools import (
    load_emails,
    get_unread_emails,
    get_emails_by_category
)
from src.prompts import CLASSIFICATION_PROMPT, VALIDATION_PROMPT


# Charger les variables d'environnement
load_dotenv()

# Configurer le LLM
llm = ChatOllama(
    model=os.getenv("LLM_MODEL"),
    temperature=float(os.getenv("LLM_TEMPERATURE"))
)
# Liste des outils disponibles
tools = [
    load_emails,
    get_unread_emails,
    get_emails_by_category
]

# Association des outils au LLM
llm_with_tools = llm.bind_tools(tools)
# Fonction d'interrogation du LLM
def ask_llm(prompt: str) -> str:
    response = llm.invoke(prompt)
    return response.content

def classify_email(subject: str, body: str) -> str:

    # Construction du prompt
    prompt = CLASSIFICATION_PROMPT.format(
        subject=subject,
        body=body
    )

    # Interrogation du LLM
    response = ask_llm(prompt)

    # Nettoyage de la réponse
    return response.strip().removeprefix("Catégorie :").strip()

def validate_request(user_request: str) -> str:

    # Construire le prompt de validation
    prompt = VALIDATION_PROMPT.format(
        user_request=user_request
    )

    # Interroger le LLM
    response = ask_llm(prompt)

    # Nettoyer la réponse
    return (
    response.strip()
    .upper()
    .removeprefix("RESULT:")
    .removeprefix("RÉSULTAT :")
    .strip()
    )