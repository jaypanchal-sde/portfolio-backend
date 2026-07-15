from app.core.email_config import Settings
from app.mail.client import resend

def send_email(to:str,subject:str,html:str):
    try:
        response =  resend.Emails.send({
                "from":Settings.FROM_EMAIL,
                "to":[to],
                "subject":subject,
                "html":html,
            })
        print(f"Email sent successfully: {response['id']}")
        return True

    except Exception as e:
        print(f"Email sending failed: {e}")
        return False