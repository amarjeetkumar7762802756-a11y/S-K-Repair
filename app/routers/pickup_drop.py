"""
Pickup & Drop request router.
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.database.models import Booking, PickupDrop
from app.models.schemas import PickupDropRequest

router = APIRouter(prefix="/api/pickup-drop", tags=["Pickup & Drop"])


@router.post("/request")
def request_pickup_drop(data: PickupDropRequest, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.job_number == data.job_number.upper()).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found")

    req = PickupDrop(
        booking_id   = booking.id,
        request_type = data.request_type,
        address      = data.address,
        scheduled_at = data.scheduled_at,
    )
    db.add(req)
    db.commit()
    return {
        "success": True,
        "message": f"{data.request_type.title()} request submitted. We will contact you shortly."
    }


@router.get("/status/{job_number}")
def get_pickup_drop_status(job_number: str, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.job_number == job_number.upper()).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found")

    rows = (
        db.query(PickupDrop)
        .filter(PickupDrop.booking_id == booking.id)
        .order_by(PickupDrop.created_at.desc())
        .all()
    )
    return [
        {
            "request_type": r.request_type,
            "address":      r.address,
            "scheduled_at": r.scheduled_at,
            "status":       r.status,
            "created_at":   str(r.created_at),
        }
        for r in rows
    ]
