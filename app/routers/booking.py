"""
Booking router — create booking, advance payment, retrieve by job number.
"""
import os
import qrcode
from datetime import datetime, date
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.database.models import Customer, Booking, RepairLog, Payment
from app.models.schemas import BookingCreate, PaymentCreate

router = APIRouter(prefix="/api/booking", tags=["Booking"])

QR_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "qrcodes")
os.makedirs(QR_DIR, exist_ok=True)


def _parse_date(date_str):
    """Return date as string (YYYY-MM-DD) or None — works for both SQLite and PostgreSQL."""
    if not date_str:
        return None
    try:
        # Already correct format
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except (ValueError, TypeError):
        return None


def _generate_job_number(db: Session) -> str:
    today = datetime.now().strftime("%Y%m%d")
    count = db.query(Booking).filter(Booking.job_number.like(f"SKR-{today}-%")).count()
    return f"SKR-{today}-{count + 1:04d}"


def _generate_qr(job_number: str, amount: float) -> str:
    upi_url = (
        f"upi://pay?pa=shankarmukhiya00121@okhdfcbank"
        f"&pn=SHANKAR+MUKHIYA"
        f"&am={amount}"
        f"&tn=Advance+for+{job_number}"
        f"&cu=INR"
    )
    qr = qrcode.make(upi_url)
    filename = f"{job_number}.png"
    qr.save(os.path.join(QR_DIR, filename))
    return filename


@router.post("/create")
def create_booking(data: BookingCreate, db: Session = Depends(get_db)):
    try:
        # Upsert customer
        customer = db.query(Customer).filter(Customer.phone == data.phone).first()
        if customer:
            customer.name    = data.name
            customer.email   = data.email
            customer.address = data.address
        else:
            customer = Customer(
                name=data.name, phone=data.phone,
                email=data.email, address=data.address
            )
            db.add(customer)
            db.flush()  # get customer.id without full commit

        job_number = _generate_job_number(db)

        booking = Booking(
            job_number     = job_number,
            customer_id    = customer.id,
            service_id     = data.service_id,
            phone_brand    = data.phone_brand,
            phone_model    = data.phone_model,
            issue_detail   = data.issue_detail,
            booking_type   = data.booking_type,
            pickup_address = data.pickup_address,
            drop_address   = data.drop_address,
            preferred_date = _parse_date(data.preferred_date),
            preferred_time = data.preferred_time,
            advance_paid   = data.advance_amount or 0,
        )
        db.add(booking)
        db.flush()

        # Initial tracking log
        log = RepairLog(booking_id=booking.id, stage="Pending", notes="Booking created")
        db.add(log)

        # Generate QR if advance > 0
        qr_file = None
        if data.advance_amount and data.advance_amount > 0:
            qr_file = _generate_qr(job_number, data.advance_amount)
            payment = Payment(
                booking_id     = booking.id,
                amount         = data.advance_amount,
                payment_type   = "advance",
                payment_method = "qr",
                qr_code_path   = qr_file,
                status         = "pending",
            )
            db.add(payment)

        db.commit()
        return {
            "success":    True,
            "job_number": job_number,
            "qr_code":    f"/static/qrcodes/{qr_file}" if qr_file else None,
            "message":    f"Booking confirmed! Your job number is {job_number}"
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/details/{job_number}")
def get_booking(job_number: str, db: Session = Depends(get_db)):
    booking = (
        db.query(Booking)
        .filter(Booking.job_number == job_number.upper())
        .first()
    )
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found")

    return {
        "job_number":    booking.job_number,
        "customer_name": booking.customer.name,
        "phone":         booking.customer.phone,
        "email":         booking.customer.email,
        "service":       booking.service.name,
        "phone_brand":   booking.phone_brand,
        "phone_model":   booking.phone_model,
        "issue_detail":  booking.issue_detail,
        "booking_type":  booking.booking_type,
        "preferred_date": str(booking.preferred_date) if booking.preferred_date else None,
        "preferred_time":booking.preferred_time,
        "status":        booking.status,
        "advance_paid":  booking.advance_paid,
        "total_amount":  booking.total_amount,
        "created_at":    str(booking.created_at),
        "logs": [
            {"stage": l.stage, "notes": l.notes, "logged_at": str(l.logged_at)}
            for l in booking.repair_logs
        ],
        "payments": [
            {"amount": p.amount, "payment_type": p.payment_type,
             "payment_method": p.payment_method, "status": p.status,
             "qr_code_path": p.qr_code_path}
            for p in booking.payments
        ],
    }


@router.post("/pay")
def record_payment(data: PaymentCreate, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.job_number == data.job_number).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found")

    qr_file = None
    if data.payment_method == "qr":
        qr_file = _generate_qr(data.job_number, data.amount)

    payment = Payment(
        booking_id     = booking.id,
        amount         = data.amount,
        payment_type   = data.payment_type,
        payment_method = data.payment_method,
        transaction_id = data.transaction_id,
        qr_code_path   = qr_file,
        status         = "success",
    )
    db.add(payment)

    if data.payment_type == "advance":
        booking.advance_paid += data.amount

    db.commit()
    return {
        "success": True,
        "qr_code": f"/static/qrcodes/{qr_file}" if qr_file else None,
        "message": "Payment recorded"
    }
