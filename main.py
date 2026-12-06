from src.llm import llm_with_tools
from src.prompts import SYSTEM_PROMPT

user_request = "Montre-moi tous mes mails."

prompt = f"""
{SYSTEM_PROMPT}

Utilisateur : {user_request}
Action : appelle réellement l'outil approprié.
Ne réponds pas par du texte.
"""

response = llm_with_tools.invoke(prompt)

print("Réponse :", response.content)
print("Outils sélectionnés :", response.tool_calls)