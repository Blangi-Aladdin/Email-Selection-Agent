# Email Selection Agent

## 1. Présentation du projet

Email Selection Agent est un prototype d'agent intelligent permettant de consulter, sélectionner et classifier des emails à partir de demandes formulées en langage naturel.

Le projet repose sur un modèle de langage local Qwen2.5-1.5B, intégré avec LangChain et orchestré avec LangGraph.

L'application fonctionne localement, sans nécessiter de clé API ni de service d'intelligence artificielle payant.

## 2. Objectifs du projet

- Concevoir un agent IA utilisant un LLM local.
- Implémenter le Tool Calling.
- Orchestrer un workflow agentique avec LangGraph.
- Classifier automatiquement des emails.
- Gérer les demandes ambiguës et hors périmètre.
- Évaluer automatiquement la fiabilité et les performances de l'agent.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3.13 | Développement |
| Qwen2.5-1.5B | Modèle de langage |
| Ollama | Exécution locale du LLM |
| LangChain | Intégration du LLM et des outils |
| LangGraph | Orchestration du workflow |
| Pydantic | Validation des données |
| JSON | Stockage des données et des évaluations |
| Python-dotenv | Gestion de la configuration |
| Git et GitHub | Gestion de versions |
| VS Code | Environnement de développement |

## 4. Fonctionnalités

- Consultation de tous les emails.
- Sélection des emails non lus.
- Classification des emails professionnels, personnels et publicitaires.
- Sélection dynamique des outils par le LLM.
- Mécanisme de nouvelle tentative (Retry).
- Validation des demandes utilisateur.
- Gestion des erreurs techniques.
- Interface interactive en ligne de commande.
- Évaluation automatique sur 45 scénarios.
## 5. Architecture du projet

```text
Email-Selection-Agent/
├── data/
│   ├── emails.json
│   └── ground_truth.json
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── llm.py
│   ├── prompts.py
│   ├── state.py
│   └── tools.py
├── tests/
│   ├── evaluate_agent.py
│   ├── test_cases.json
│   ├── evaluation_report.json
│   └── evaluation_baseline_v1.json
├── .env.example
├── .gitignore
├── generate_dataset.py
├── main.py
├── requirements.txt
└── README.md
```

### Responsabilités des composants

| Fichier | Responsabilité |
|---|---|
| `main.py` | Interface utilisateur et lancement de l'agent |
| `agent.py` | Construction et orchestration du workflow LangGraph |
| `llm.py` | Configuration et interaction avec le LLM |
| `prompts.py` | Instructions, classification et validation |
| `state.py` | Gestion de l'état du workflow |
| `tools.py` | Consultation, filtrage et classification des emails |
| `generate_dataset.py` | Génération des données fictives |
| `evaluate_agent.py` | Évaluation automatique de l'agent |

## 6. Architecture du workflow LangGraph

```mermaid
flowchart TD
    A([START]) --> B[Validation de la demande]
    B --> C{Type de demande}
    C -->|VALID| D[LLM - Sélection de l'outil]
    C -->|AMBIGUOUS| E[Demande de clarification]
    C -->|OUT_OF_SCOPE| F[Refus]
    C -->|VALIDATION_ERROR| G[Erreur de validation]
    D --> H{Tool Calling réussi ?}
    H -->|Oui| I[Exécution de l'outil]
    H -->|Non| J[Retry - Maximum 3 tentatives]
    J --> D
    J -->|Tentatives épuisées| K[Message d'échec]
    I --> L[LLM - Génération de la réponse]
    L --> M([END])
    E --> M
    F --> M
    G --> M
    K --> M
```

## 7. Outils disponibles

| Outil | Fonction |
|---|---|
| `fetch_all` | Récupération de tous les emails |
| `fetch_unread` | Récupération des emails non lus |
| `fetch_by_category` | Sélection des emails selon leur catégorie |

Le LLM sélectionne dynamiquement l'outil adapté à la demande utilisateur. LangGraph assure l'orchestration des différentes étapes du traitement.

Un mécanisme de Retry autorise jusqu'à trois tentatives de Tool Calling.

## 8. Évaluation des performances

L'agent a été évalué automatiquement sur un jeu de 30 emails fictifs, répartis équitablement entre trois catégories, et 45 scénarios de test.

### Résultats de référence

| Indicateur | Résultat |
|---|---:|
| Nombre de scénarios | 45 |
| Scénarios réussis | 22 |
| Scénarios échoués | 23 |
| Task Success Rate | 48,89 % |
| Objectif de réussite | 95 % |

Le rapport de référence est disponible dans `tests/evaluation_baseline_v1.json`.

L'évaluation vérifie la validation des demandes, la sélection des outils, leurs arguments et les identifiants des emails retournés.

## 9. Limites actuelles

- Fiabilité insuffisante de la classification des emails.
- Difficultés de compréhension de certaines reformulations.
- Tool Calling parfois incorrect.
- Temps de réponse élevé.
- Absence de mémoire conversationnelle persistante.
- Absence de connexion à une messagerie réelle.
- Absence d'évaluation automatique de la fidélité des réponses finales.
- Jeu de données fictif de taille limitée.

## 10. Perspectives d'amélioration

- Optimisation du Prompt Engineering.
- Amélioration du Tool Calling.
- Optimisation de la classification.
- Réduction du temps d'inférence.
- Mise en cache des résultats de classification.
- Mise en place du monitoring.
- Extension du jeu de données et des scénarios de test.
- Intégration d'une messagerie réelle.
- Développement d'une interface graphique.
- Étude d'une évolution vers une architecture multi-agents.

Cette première version constitue une preuve de concept (PoC) servant de base technique et expérimentale aux futures améliorations.

## 11. Installation du projet

### Prérequis

- Python 3.13
- Git
- Ollama
- VS Code (recommandé)

### 11.1. Cloner le dépôt

```powershell
git clone https://github.com/Blangi-Aladdin/Email-Selection-Agent.git
cd Email-Selection-Agent
```

### 11.2. Créer l'environnement virtuel

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 11.3. Installer les dépendances

```powershell
pip install -r requirements.txt
```

### 11.4. Installer Ollama et télécharger le modèle

Télécharger et installer Ollama depuis https://ollama.com/download.

```powershell
ollama pull qwen2.5:1.5b
```

### 11.5. Configurer l'environnement

```powershell
Copy-Item .env.example .env
```

Configuration :

```env
LLM_MODEL=qwen2.5:1.5b
LLM_TEMPERATURE=0
```

## 12. Exécution de l'application

Vérifier qu'Ollama est démarré, puis exécuter depuis la racine du projet :

```powershell
python main.py
```

### Exemples de demandes

- Affiche-moi tous mes mails.
- Montre-moi les mails non lus.
- Affiche-moi les mails professionnels.
- Montre-moi les mails personnels.
- Affiche-moi les mails publicitaires.

Pour quitter l'application, saisir `exit`.

## 13. Exécution de l'évaluation

```powershell
python tests/evaluate_agent.py
```

Les résultats sont enregistrés dans :

`tests/evaluation_report.json`

L'évaluation complète peut prendre plusieurs dizaines de minutes, voire davantage, selon les performances matérielles.

Le rapport initial de référence est conservé séparément dans `tests/evaluation_baseline_v1.json`.

## 14. Statut du projet

- Version prévue : v1.0.0
- Maturité : preuve de concept (PoC)
- Exécution : locale
- État : prototype fonctionnel, optimisations futures prévues.

## 15. Auteur

Ala Eddine Blangi

Élève ingénieur en informatique — UTBM

Projet personnel d'apprentissage et d'expérimentation en IA agentique.