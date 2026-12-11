"""
Generate a static UPI QR code for SHANKAR MUKHIYA.
This QR opens any UPI app with UPI ID pre-filled.
Run once: python generate_static_qr.py
"""
import qrcode
import os
from io import BytesIO

UPI_ID   = "shankarmukhiya00121@okhdfcbank"
UPI_NAME = "SHANKAR MUKHIYA"

# Static QR (no fixed amount — customer enters amount)
upi_url = f"upi://pay?pa={UPI_ID}&pn={UPI_NAME.replace(' ','+')}&cu=INR"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4,
)
qr.add_data(upi_url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

out = os.path.join("app", "static", "qrcodes", "shop_upi_qr.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out)
print(f"✅ Static UPI QR saved: {out}")
print(f"   UPI ID  : {UPI_ID}")
print(f"   Name    : {UPI_NAME}")
print(f"   URL     : /static/qrcodes/shop_upi_qr.png")
