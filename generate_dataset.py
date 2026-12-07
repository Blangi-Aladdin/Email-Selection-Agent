import json
from pathlib import Path

# Chemins des fichiers
emails_path = Path("data/emails.json")
truth_path = Path("data/ground_truth.json")

# Charger les quatre mails existants
with open(emails_path, "r", encoding="utf-8") as file:
    emails = json.load(file)

# Conserver uniquement les quatre mails initiaux
emails = [email for email in emails if email["id"] in (1, 2, 3, 4)]

# Catégories de référence
ground_truth = {
    "1": "Professionnel",
    "2": "Personnel",
    "3": "Publicitaire",
    "4": "Professionnel"
}

# Nouveaux mails : expéditeur, objet, contenu, catégorie
new_emails = [
    # 8 mails professionnels
    ("rh", "Contrat de travail", "Merci de signer votre contrat.", "Professionnel"),
    ("direction", "Rapport mensuel", "Envoyez le rapport avant vendredi.", "Professionnel"),
    ("client", "Livraison du projet", "Pouvez-vous confirmer la livraison ?", "Professionnel"),
    ("collegue", "Formation Python", "Votre inscription à la formation interne est validée.", "Professionnel"),
    ("recruteur", "Candidature", "Votre candidature a été retenue.", "Professionnel"),
    ("manager", "Déjeuner d'équipe", "Déjeuner de travail pour préparer le prochain projet.", "Professionnel"),
    ("support", "Incident serveur", "Merci de vérifier les erreurs de production.", "Professionnel"),
    ("partenaire", "Conférence IA", "Vous représenterez notre entreprise à la conférence.", "Professionnel"),

    # 9 mails personnels
    ("famille", "Anniversaire", "Viens fêter mon anniversaire dimanche.", "Personnel"),
    ("ami", "Vacances", "On organise un voyage ensemble ?", "Personnel"),
    ("frere", "Nouvelles", "Comment vas-tu cette semaine ?", "Personnel"),
    ("cousin", "Mariage", "Nous vous invitons à notre mariage.", "Personnel"),
    ("parent", "Dîner", "On mange ensemble ce soir ?", "Personnel"),
    ("ami", "Football", "Tu viens jouer samedi ?", "Personnel"),
    ("voisin", "Clés", "Peux-tu récupérer mes clés ?", "Personnel"),
    ("ami", "Projet de vacances", "Voici notre programme pour cet été.", "Personnel"),
    ("soeur", "Entretien", "Comment s'est passé ton entretien ? Bisous.", "Personnel"),

    # 9 mails publicitaires
    ("boutique", "Soldes", "Profitez de 40 % de réduction.", "Publicitaire"),
    ("voyage", "Offre vacances", "Réservez maintenant à prix réduit.", "Publicitaire"),
    ("magasin", "Vente privée", "Découvrez nos offres exclusives.", "Publicitaire"),
    ("banque", "Offre de crédit", "Souscrivez à notre offre promotionnelle.", "Publicitaire"),
    ("formation", "Formation IA", "Achetez notre formation avec 30 % de réduction.", "Publicitaire"),
    ("logiciel", "Solution entreprise", "Essayez notre logiciel professionnel gratuitement.", "Publicitaire"),
    ("restaurant", "Invitation exclusive", "Réservez votre table et bénéficiez de 20 % de réduction.", "Publicitaire"),
    ("recrutement", "Boostez votre carrière", "Achetez notre abonnement premium pour trouver un emploi.", "Publicitaire"),
    ("assurance", "Offre professionnelle", "Souscrivez aujourd'hui et économisez 200 euros.", "Publicitaire")
]

# Ajouter les nouveaux mails
for email_id, (sender, subject, body, category) in enumerate(new_emails, start=5):

    emails.append({
        "id": email_id,
        "sender": f"{sender}@example.com",
        "subject": subject,
        "body": body,
        "date": "2026-12-07",
        "read": email_id % 3 == 0
    })

    ground_truth[str(email_id)] = category

# Sauvegarder les mails
with open(emails_path, "w", encoding="utf-8") as file:
    json.dump(emails, file, ensure_ascii=False, indent=4)

# Sauvegarder les catégories de référence
with open(truth_path, "w", encoding="utf-8") as file:
    json.dump(ground_truth, file, ensure_ascii=False, indent=4)

print(f"Dataset généré : {len(emails)} mails")