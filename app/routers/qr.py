"""
Dedicated QR code router.
Generates UPI payment QR codes on demand and returns both
the image file path and a base64-encoded data URI for inline display.
"""
import os
import base64
import qrcode
from io import BytesIO
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional

from app.config import settings

router = APIRouter(prefix="/api/qr", tags=["QR Code"])

QR_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "qrcodes")
os.makedirs(QR_DIR, exist_ok=True)

# ── Shop UPI ID — loaded from .env ──────────────────────────────
SHOP_UPI_ID   = settings.SHOP_UPI_ID
SHOP_NAME     = settings.SHOP_UPI_NAME


class QRRequest(BaseModel):
    job_number: str
    amount: float
    description: Optional[str] = "Repair Advance"


def _make_upi_qr(job_number: str, amount: float, description: str) -> tuple[str, str]:
    """
    Build a UPI intent URL and generate a QR code PNG.
    Returns (file_path, base64_data_uri).
    """
    upi_url = (
        f"upi://pay"
        f"?pa={SHOP_UPI_ID}"
        f"&pn={SHOP_NAME.replace(' ', '+')}"
        f"&am={amount:.2f}"
        f"&tn={description.replace(' ', '+')}-{job_number}"
        f"&cu=INR"
    )

    # High error-correction so logo can be overlaid in future
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(upi_url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#1a1a2e", back_color="white")

    # Save to disk
    filename  = f"{job_number}-{int(amount)}.png"
    file_path = os.path.join(QR_DIR, filename)
    img.save(file_path)

    # Also encode as base64 for inline display
    buf = BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode()
    data_uri = f"data:image/png;base64,{b64}"

    return file_path, data_uri, filename


@router.post("/generate")
def generate_qr(data: QRRequest):
    """
    Generate a UPI QR code for a booking advance/payment.
    Returns both a static file URL and an inline base64 data URI.
    """
    if data.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")

    try:
        file_path, data_uri, filename = _make_upi_qr(
            data.job_number, data.amount, data.description
        )
        return {
            "job_number": data.job_number,
            "amount":     data.amount,
            "upi_id":     SHOP_UPI_ID,
            "shop_name":  SHOP_NAME,
            "file_url":   f"/static/qrcodes/{filename}",
            "data_uri":   data_uri,          # embed directly in <img src="">
            "upi_url":    (
                f"upi://pay?pa={SHOP_UPI_ID}&pn={SHOP_NAME.replace(' ','+')}",
                f"&am={data.amount:.2f}&tn={data.description}-{data.job_number}&cu=INR"
            )
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/image/{filename}")
def get_qr_image(filename: str):
    """Serve a previously generated QR code PNG."""
    path = os.path.join(QR_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="QR image not found")
    return FileResponse(path, media_type="image/png")


@router.get("/receipt/{job_number}")
def get_receipt_qr(job_number: str, amount: float = 0):
    """
    Quick endpoint used by booking confirmation page to fetch / regenerate
    the QR for a specific job number.
    """
    # Look for existing file first
    import glob
    pattern = os.path.join(QR_DIR, f"{job_number}*.png")
    matches = glob.glob(pattern)
    if matches and amount == 0:
        filename = os.path.basename(matches[0])
        with open(matches[0], "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        return {
            "file_url": f"/static/qrcodes/{filename}",
            "data_uri": f"data:image/png;base64,{b64}"
        }

    if amount <= 0:
        raise HTTPException(status_code=400, detail="Provide amount to generate a new QR")

    _, data_uri, filename = _make_upi_qr(job_number, amount, "Repair Payment")
    return {
        "file_url": f"/static/qrcodes/{filename}",
        "data_uri": data_uri
    }
