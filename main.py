from src.agent import graph
from langchain_core.messages import HumanMessage

# Demande utilisateur
user_request = "Affiche-moi les mails non lus."
# Initialisation de l'état
initial_state = {
    "messages": [HumanMessage(content=user_request)]
}

# Exécution du workflow
result = graph.invoke(initial_state)

# Affichage de la réponse finale
print(result["messages"][-1].content)