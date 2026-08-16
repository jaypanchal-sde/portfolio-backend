import logging
import time
from datetime import datetime, timezone

from app.schemas.contact import ContactRequest
from app.mail.mail_service import send_email
from app.mail.template import owner_email_template
from app.core.email_config import Settings

logger = logging.getLogger("portfolio_backend")


def process_contact(
    contact: ContactRequest,
    request_received_utc: datetime | None = None,
    request_received_perf: float | None = None,
):
    if request_received_utc is None:
        request_received_utc = datetime.now(timezone.utc)
    if request_received_perf is None:
        request_received_perf = time.perf_counter()

    logger.info(
        "Contact processing started: request_received_utc=%s app_processing_started_utc=%s",
        request_received_utc.isoformat(),
        datetime.now(timezone.utc).isoformat(),
    )

    start_time = time.perf_counter()
    owner_sent = send_email(
        to=Settings.OWNER_EMAIL,
        subject=f"🚀 New Portfolio Inquiry from {contact.name}",
        html=owner_email_template(contact),
        request_received_utc=request_received_utc,
        request_received_perf=request_received_perf,
    )

    total_processing_time = time.perf_counter() - request_received_perf
    logger.info(
        "Contact processing complete: total_request_processing_time_seconds=%.3f app_processing_time_seconds=%.3f owner_sent=%s request_received_utc=%s",
        total_processing_time,
        time.perf_counter() - start_time,
        owner_sent,
        request_received_utc.isoformat(),
    )

    if owner_sent:
        print("✅ Owner notification sent")
    else:
        print("❌ Owner notification failed")