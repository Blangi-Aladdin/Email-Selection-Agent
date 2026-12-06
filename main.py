from src.tools import load_emails
from src.llm import ask_llm

# Charger les mails
emails = load_emails()

# Parcourir les mails
for email in emails:

    prompt = f"""
    Tu es un assistant spécialisé dans la classification des mails.

    Règles de classification :
    - Professionnel : travail, stage, recrutement, réunion.
    - Personnel : famille, amis, vie privée.
    - Publicitaire : promotions, offres commerciales.

    Exemples :

    Objet : Proposition de CDI
    Contenu : Nous souhaitons vous recruter.
    Catégorie : Professionnel

    Objet : Anniversaire
    Contenu : Viens fêter mon anniversaire dimanche.
    Catégorie : Personnel

    Objet : Soldes d'hiver
    Contenu : Bénéficiez de 30 % de réduction.
    Catégorie : Publicitaire

    Maintenant, classifie ce mail :

    Objet : {email.subject}
    Contenu : {email.body}
    Catégorie :
    """

    response = ask_llm(prompt)
    response = response.strip().removeprefix("Catégorie :").strip()

    print("Objet :", email.subject)
    print("Catégorie :", response)
    print("-------------------------")