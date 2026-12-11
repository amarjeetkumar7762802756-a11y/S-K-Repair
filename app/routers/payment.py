from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from app.config import settings

router = APIRouter()

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get("/payment")
def payment_page(request: Request):

    return templates.TemplateResponse(
        "payment.html",
        {
            "request": request,
            "shop_name": settings.SHOP_NAME,
            "upi_id": settings.SHOP_UPI_ID,
            "upi_name": settings.SHOP_UPI_NAME
        }
    )