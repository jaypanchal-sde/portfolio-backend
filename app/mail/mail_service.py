import logging
import time
from datetime import datetime, timezone

from app.core.email_config import Settings
from app.mail.client import resend

logger = logging.getLogger("portfolio_backend")


def send_email(
    to: str,
    subject: str,
    html: str,
    request_received_utc: datetime | None = None,
    request_received_perf: float | None = None,
):
    if request_received_utc is None:
        request_received_utc = datetime.now(timezone.utc)
    if request_received_perf is None:
        request_received_perf = time.perf_counter()

    resend_started_utc = datetime.now(timezone.utc)
    resend_started_perf = time.perf_counter()
    logger.info(
        "Resend API call started: request_received_utc=%s resend_started_utc=%s to=%s",
        request_received_utc.isoformat(),
        resend_started_utc.isoformat(),
        to,
    )

    try:
        response = resend.Emails.send({
            "from": Settings.FROM_EMAIL,
            "to": [to],
            "subject": subject,
            "html": html,
        })

        resend_elapsed = time.perf_counter() - resend_started_perf
        logger.info(
            "Resend API call completed: resend_elapsed_seconds=%.3f response_id=%s request_received_utc=%s",
            resend_elapsed,
            response.get("id"),
            request_received_utc.isoformat(),
        )
        print(f"Email sent successfully: {response['id']}")
        return True

    except Exception as e:
        resend_elapsed = time.perf_counter() - resend_started_perf
        logger.exception(
            "Resend API call failed: resend_elapsed_seconds=%.3f request_received_utc=%s error=%s",
            resend_elapsed,
            request_received_utc.isoformat(),
            str(e),
        )
        print(f"Email sending failed: {e}")
        return False