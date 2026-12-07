import json
from pathlib import Path
import time
from langchain_core.messages import AIMessage
from langchain_core.messages import ToolMessage


# Chemin racine du projet
ROOT_DIR = Path(__file__).resolve().parent.parent

import sys

sys.path.insert(0, str(ROOT_DIR))

from src.agent import graph
from langchain_core.messages import HumanMessage

# Fonction de chargement des fichiers JSON
def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)

# Chargement des données
test_cases = load_json(ROOT_DIR / "tests/test_cases.json")
emails = load_json(ROOT_DIR / "data/emails.json")
ground_truth = load_json(ROOT_DIR / "data/ground_truth.json")

# Vérification
print("Nombre de scénarios :", len(test_cases))
print("Nombre de mails :", len(emails))
print("Nombre de références :", len(ground_truth))

def get_expected_ids(test_case):

    tool = test_case["expected_tool"]

    # Tous les mails
    if tool == "fetch_all":
        return [email["id"] for email in emails]

    # Mails non lus
    elif tool == "fetch_unread":
        return [
            email["id"] for email in emails
            if not email["read"]
        ]

    # Mails par catégorie
    elif tool == "fetch_by_category":
        category = test_case["category"]

        return [
            int(email_id)
            for email_id, label in ground_truth.items()
            if label == category
        ]

    # Aucun mail attendu
    return []

def run_test(test_case):

    # Initialisation de l'état
    initial_state = {
        "messages": [
            HumanMessage(content=test_case["query"])
        ]
    }

    # Début du chronométrage
    start_time = time.perf_counter()

    # Exécution du workflow
    result = graph.invoke(initial_state)

    # Calcul du temps d'exécution
    duration = time.perf_counter() - start_time

    return result, duration

result, duration = run_test(test_cases[0])

def get_actual_tool(result):

    # Parcourir les messages du workflow
    for message in result["messages"]:

        # Identifier un appel d'outil
        if isinstance(message, AIMessage) and message.tool_calls:

            tool_call = message.tool_calls[0]

            return tool_call["name"], tool_call["args"]

    # Aucun outil sélectionné
    return None, {}

def get_actual_ids(result):

    for message in result["messages"]:

        if isinstance(message, ToolMessage):

            # Convertir le résultat JSON en liste Python
            returned_emails = json.loads(message.content)

            # Extraire les identifiants
            return [email["id"] for email in returned_emails]

    return []

def compare_results(test_case, result):

    actual_tool, actual_args = get_actual_tool(result)
    actual_ids = get_actual_ids(result)
    expected_ids = get_expected_ids(test_case)

    # Comparaison de l'outil
    tool_correct = actual_tool == test_case["expected_tool"]

    # Comparaison des arguments
    expected_args = {}

    if "category" in test_case:
        expected_args = {"category": test_case["category"]}

    args_correct = actual_args == expected_args

    # Comparaison des identifiants
    ids_correct = sorted(actual_ids) == sorted(expected_ids)
    # Déterminer la validation attendue
    behavior = test_case.get("expected_behavior")

    if behavior == "reject":
        expected_validation = "OUT_OF_SCOPE"

    elif behavior == "clarify":
        expected_validation = "AMBIGUOUS"

    else:
        expected_validation = "VALID"

    # Comparer la validation
    validation_correct = (
        result["validation"] == expected_validation
    )
    return {
    "tool_correct": tool_correct,
    "args_correct": args_correct,
    "ids_correct": ids_correct,
    "validation_correct": validation_correct
    }

def is_task_successful(comparison):

    return all(comparison.values())

#bloc de test temporaire
report = []
selected_tests = range(len(test_cases))

for index in selected_tests:

    test_case = test_cases[index]
    print(f"Test {index + 1}/{len(test_cases)} : {test_case['query']}")
    try:
        result, duration = run_test(test_case)
        comparison = compare_results(test_case, result)

        report.append({
            "id": test_case["id"],
            "query": test_case["query"],
            "validation": result["validation"],
            "comparison": comparison,
            "success": is_task_successful(comparison),
            "duration": round(duration, 2),
            "error": None
        })

    except Exception as error:
        report.append({
            "id": test_case["id"],
            "query": test_case["query"],
            "success": False,
            "error": str(error)
        })
total = len(report)

successful = sum(
    1 for item in report if item["success"]
)

summary = {
    "total_tests": total,
    "successful_tests": successful,
    "failed_tests": total - successful,
    "task_success_rate": round(successful / total * 100, 2)
}

evaluation = {
    "summary": summary,
    "details": report
}

# Chemin du rapport
report_path = ROOT_DIR / "tests/evaluation_report.json"

# Enregistrement du rapport
with open(report_path, "w", encoding="utf-8") as file:
    json.dump(evaluation, file, indent=4, ensure_ascii=False)
print("Rapport enregistré :", report_path)