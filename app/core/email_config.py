from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    RESEND_API_KEY = os.getenv("RESEND_API_KEY")
    FROM_EMAIL = os.getenv("FROM_EMAIL")
    OWNER_EMAIL = os.getenv("OWNER_EMAIL")