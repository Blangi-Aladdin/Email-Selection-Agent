import json
from pydantic import BaseModel

# Schéma de validation d'un mail
class Email(BaseModel):
    id: int
    sender: str
    subject: str
    body: str
    date: str
    read: bool

# Fonction de chargement des mails
def load_emails():
    with open("data/emails.json", "r", encoding="utf-8") as file:
        emails = json.load(file)

    return [Email.model_validate(email) for email in emails]