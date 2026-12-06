import json
from pydantic import BaseModel
from langchain_core.tools import tool

# Schéma de validation d'un mail
class Email(BaseModel):
    id: int
    sender: str
    subject: str
    body: str
    date: str
    read: bool

# Fonction de chargement des mails
@tool("fetch_all")
def load_emails():
    """Retrieve ALL emails, including read and unread emails."""

    with open("data/emails.json", "r", encoding="utf-8") as file:
        emails = json.load(file)

    return [
        Email.model_validate(email).model_dump()
        for email in emails
    ]
@tool("fetch_unread")
def get_unread_emails():
    """Retrieve ONLY unread emails. Exclude all read emails."""

    emails = load_emails.invoke({})

    return [
        email for email in emails
        if not email["read"]
    ]