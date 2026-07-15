from fastapi import APIRouter, BackgroundTasks
from app.schemas.contact import ContactRequest
from app.services.contact_services import process_contact

router = APIRouter(
    prefix="/api/contact",
    tags=["Contact"],
)


@router.post("/")
def send_contact(
    contact: ContactRequest,
    background_tasks: BackgroundTasks,
):

    background_tasks.add_task(process_contact, contact)

    return {
        "success": True,
        "message": "Your message has been received successfully."
    }