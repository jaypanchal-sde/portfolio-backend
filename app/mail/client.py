import resend
from app.core.email_config import Settings


resend.api_key = Settings.RESEND_API_KEY
