"""
Admin router — full dashboard, bookings, status update, amount, pickup management.
"""
from fastapi import APIRouter, HTTPException, Header, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from app.database.db import get_db
from app.database.models import Booking, Customer, Service, Payment, RepairLog, PickupDrop

router = APIRouter(prefix="/api/admin", tags=["Admin"])

ADMIN_SECRET = "skrepair-admin-2024"


def _verify(secret: Optional[str]):
    if secret != ADMIN_SECRET:
        raise HTTPException(status_code=403, detail="Unauthorized")


# ── Dashboard stats ──────────────────────────────────────────
@router.get("/dashboard")
def dashboard(x_admin_secret: Optional[str] = Header(None), db: Session = Depends(get_db)):
    _verify(x_admin_secret)
    total   = db.query(Booking).count()
    pending = db.query(Booking).filter(Booking.status == "Pending").count()
    repair  = db.query(Booking).filter(Booking.status == "Repairing").count()
    testing = db.query(Booking).filter(Booking.status == "Testing").count()
    ready   = db.query(Booking).filter(Booking.status == "Ready for Pickup").count()
    done    = db.query(Booking).filter(Booking.status == "Completed").count()
    cancelled = db.query(Booking).filter(Booking.status == "Cancelled").count()
    revenue = db.query(func.coalesce(func.sum(Payment.amount), 0)).filter(Payment.status == "success").scalar()
    pending_pd = db.query(PickupDrop).filter(PickupDrop.status == "Pending").count()
    return {
        "total_bookings":   total,
        "pending":          pending,
        "repairing":        repair,
        "testing":          testing,
        "ready_for_pickup": ready,
        "completed":        done,
        "cancelled":        cancelled,
        "total_revenue":    float(revenue),
        "pending_pickups":  pending_pd,
    }


# ── All bookings ─────────────────────────────────────────────
@router.get("/bookings")
def all_bookings(
    status: Optional[str] = None,
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    q = db.query(Booking)
    if status:
        q = q.filter(Booking.status == status)
    bookings = q.order_by(Booking.created_at.desc()).all()
    return [
        {
            "job_number":   b.job_number,
            "name":         b.customer.name,
            "phone":        b.customer.phone,
            "email":        b.customer.email,
            "service":      b.service.name,
            "phone_brand":  b.phone_brand,
            "phone_model":  b.phone_model,
            "issue_detail": b.issue_detail,
            "status":       b.status,
            "booking_type": b.booking_type,
            "preferred_date": str(b.preferred_date) if b.preferred_date else None,
            "preferred_time": b.preferred_time,
            "advance_paid": b.advance_paid,
            "total_amount": b.total_amount,
            "created_at":   str(b.created_at),
        }
        for b in bookings
    ]


# ── Single booking detail (for admin modal) ──────────────────
@router.get("/booking/{job_number}")
def get_booking_detail(
    job_number: str,
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    b = db.query(Booking).filter(Booking.job_number == job_number.upper()).first()
    if not b:
        raise HTTPException(status_code=404, detail="Not found")
    logs = db.query(RepairLog).filter(RepairLog.booking_id == b.id).order_by(RepairLog.logged_at).all()
    payments = db.query(Payment).filter(Payment.booking_id == b.id).all()
    pickups  = db.query(PickupDrop).filter(PickupDrop.booking_id == b.id).all()
    return {
        "job_number":    b.job_number,
        "name":          b.customer.name,
        "phone":         b.customer.phone,
        "email":         b.customer.email,
        "address":       b.customer.address,
        "service":       b.service.name,
        "phone_brand":   b.phone_brand,
        "phone_model":   b.phone_model,
        "issue_detail":  b.issue_detail,
        "booking_type":  b.booking_type,
        "preferred_date":str(b.preferred_date) if b.preferred_date else None,
        "preferred_time":b.preferred_time,
        "status":        b.status,
        "advance_paid":  b.advance_paid,
        "total_amount":  b.total_amount,
        "created_at":    str(b.created_at),
        "logs":     [{"stage": l.stage, "notes": l.notes, "updated_by": l.updated_by, "logged_at": str(l.logged_at)} for l in logs],
        "payments": [{"amount": p.amount, "type": p.payment_type, "method": p.payment_method, "status": p.status, "paid_at": str(p.paid_at)} for p in payments],
        "pickups":  [{"type": pd.request_type, "address": pd.address, "status": pd.status, "created_at": str(pd.created_at)} for pd in pickups],
    }


# ── Update repair status ─────────────────────────────────────
@router.post("/update-status")
def update_status(
    job_number: str,
    status: str,
    notes: Optional[str] = "",
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    valid = ["Pending", "Repairing", "Testing", "Ready for Pickup", "Completed", "Cancelled"]
    if status not in valid:
        raise HTTPException(status_code=400, detail=f"Invalid status")
    b = db.query(Booking).filter(Booking.job_number == job_number.upper()).first()
    if not b:
        raise HTTPException(status_code=404, detail="Job number not found")
    b.status = status
    log = RepairLog(booking_id=b.id, stage=status, notes=notes, updated_by="Admin")
    db.add(log)
    db.commit()
    return {"success": True, "job_number": job_number, "new_status": status}


# ── Set total amount ─────────────────────────────────────────
@router.post("/set-amount/{job_number}")
def set_total_amount(
    job_number: str,
    amount: float,
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    b = db.query(Booking).filter(Booking.job_number == job_number.upper()).first()
    if not b:
        raise HTTPException(status_code=404, detail="Job number not found")
    b.total_amount = amount
    db.commit()
    return {"success": True}


# ── Pickup/Drop requests ─────────────────────────────────────
@router.get("/pickups")
def all_pickups(
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    rows = db.query(PickupDrop).order_by(PickupDrop.created_at.desc()).all()
    return [
        {
            "id":           pd.id,
            "job_number":   pd.booking.job_number,
            "customer":     pd.booking.customer.name,
            "phone":        pd.booking.customer.phone,
            "request_type": pd.request_type,
            "address":      pd.address,
            "scheduled_at": pd.scheduled_at,
            "status":       pd.status,
            "created_at":   str(pd.created_at),
        }
        for pd in rows
    ]


@router.post("/pickup-status")
def update_pickup_status(
    pickup_id: int,
    status: str,
    x_admin_secret: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    _verify(x_admin_secret)
    pd = db.query(PickupDrop).filter(PickupDrop.id == pickup_id).first()
    if not pd:
        raise HTTPException(status_code=404, detail="Request not found")
    pd.status = status
    db.commit()
    return {"success": True}
