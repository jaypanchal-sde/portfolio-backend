import logging
import time
from datetime import datetime, timezone

from fastapi import APIRouter, BackgroundTasks

from app.schemas.contact import ContactRequest
from app.services.contact_services import process_contact

logger = logging.getLogger("portfolio_backend")

router = APIRouter(
    prefix="/api/contact",
    tags=["Contact"],
)


@router.post("/")
def send_contact(
    contact: ContactRequest,
    background_tasks: BackgroundTasks,
):
    request_received_utc = datetime.now(timezone.utc)
    request_received_perf = time.perf_counter()

    # The first request after a Render idle period usually has a large "cold start" gap before this
    # log appears. The following timing values separate the app's own work from the Resend network
    # delay: request_received_utc shows when the request hit the app, and the background task logs
    # show how long the app and Resend took afterwards.
    logger.info(
        "Contact request received: endpoint=/api/contact/ request_received_utc=%s request_name=%s",
        request_received_utc.isoformat(),
        contact.name,
    )

    background_tasks.add_task(
        process_contact,
        contact,
        request_received_utc=request_received_utc,
        request_received_perf=request_received_perf,
    )

    return {
        "success": True,
        "message": "Your message has been received successfully."
    }