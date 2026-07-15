from app.schemas.contact import ContactRequest
from app.mail.mail_service import send_email
from app.mail.template import owner_email_template
from app.core.email_config import Settings


def process_contact(contact: ContactRequest):

    owner_sent = send_email(
        to=Settings.OWNER_EMAIL,
        subject=f"🚀 New Portfolio Inquiry from {contact.name}",
        html=owner_email_template(contact),
    )

    if owner_sent:
        print("✅ Owner notification sent")
    else:
        print("❌ Owner notification failed")