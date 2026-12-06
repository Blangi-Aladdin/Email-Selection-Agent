from src.tools import load_emails

# Charger et valider les mails
emails = load_emails()

# Afficher le nombre de mails
print("Nombre de mails :", len(emails))

# Afficher les objets des mails
for email in emails:
    print(email.id, email.subject)