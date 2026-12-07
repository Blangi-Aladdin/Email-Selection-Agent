from src.agent import graph
from langchain_core.messages import HumanMessage

print("Bienvenue dans Email Selection Agent")
print("Tapez 'exit' pour quitter.")

while True:

    # Récupération de la demande utilisateur
    user_request = input("\nVous : ")

    # Condition d'arrêt
    if user_request.strip().lower() == "exit":
        break

    # Initialisation de l'état
    initial_state = {
        "messages": [HumanMessage(content=user_request)]
    }

    try:
        # Exécution du workflow
        result = graph.invoke(initial_state)

        # Affichage de la réponse
        print("\nAgent :", result["messages"][-1].content)

    except Exception as error:
        print("\nAgent : Une erreur technique est survenue.")
        print("Détail :", error)