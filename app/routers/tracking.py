"""
Live repair tracking router.
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.database.models import Booking, RepairLog
from app.models.schemas import BookingStatusUpdate

router = APIRouter(prefix="/api/tracking", tags=["Tracking"])

STAGES = ["Pending", "Repairing", "Testing", "Ready for Pickup"]


@router.get("/{job_number}")
def track_repair(job_number: str, db: Session = Depends(get_db)):
    booking = (
        db.query(Booking)
        .filter(Booking.job_number == job_number.upper())
        .first()
    )
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found. Please check and try again.")

    current_stage_index = STAGES.index(booking.status) if booking.status in STAGES else 0

    return {
        "job_number":          booking.job_number,
        "customer_name":       booking.customer.name,
        "service":             booking.service.name,
        "device":              f"{booking.phone_brand} {booking.phone_model}",
        "booking_type":        booking.booking_type,
        "current_status":      booking.status,
        "current_stage_index": current_stage_index,
        "stages":              STAGES,
        "created_at":          str(booking.created_at),
        "logs": [
            {"stage": l.stage, "notes": l.notes, "logged_at": str(l.logged_at)}
            for l in booking.repair_logs
        ],
    }


@router.post("/update")
def update_status(data: BookingStatusUpdate, db: Session = Depends(get_db)):
    valid = STAGES + ["Completed", "Cancelled"]
    if data.status not in valid:
        raise HTTPException(status_code=400, detail=f"Invalid status. Valid: {valid}")

    booking = db.query(Booking).filter(Booking.job_number == data.job_number.upper()).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Job number not found")

    booking.status = data.status
    log = RepairLog(
        booking_id = booking.id,
        stage      = data.status,
        notes      = data.notes,
        updated_by = data.updated_by or "Technician",
    )
    db.add(log)
    db.commit()
    return {"success": True, "job_number": data.job_number, "new_status": data.status}
