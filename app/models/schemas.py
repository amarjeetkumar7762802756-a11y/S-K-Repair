"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date


# ─── Customer ───────────────────────────────────────────
class CustomerCreate(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    address: Optional[str] = None


# ─── Booking ────────────────────────────────────────────
class BookingCreate(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    address: Optional[str] = None
    service_id: int
    phone_brand: str
    phone_model: str
    issue_detail: Optional[str] = None
    booking_type: str           # walkin | pickup | drop
    pickup_address: Optional[str] = None
    drop_address: Optional[str] = None
    preferred_date: Optional[str] = None
    preferred_time: Optional[str] = None
    advance_amount: Optional[float] = 0


class BookingStatusUpdate(BaseModel):
    job_number: str
    status: str
    notes: Optional[str] = None
    updated_by: Optional[str] = "Technician"


# ─── Pricing ────────────────────────────────────────────
class PriceQuery(BaseModel):
    brand: str
    model: str
    service_id: int


# ─── Pickup / Drop ──────────────────────────────────────
class PickupDropRequest(BaseModel):
    job_number: str
    request_type: str           # pickup | drop
    address: str
    scheduled_at: Optional[str] = None


# ─── Payment ────────────────────────────────────────────
class PaymentCreate(BaseModel):
    job_number: str
    amount: float
    payment_type: str           # advance | final | partial
    payment_method: str         # upi | qr | cash | online
    transaction_id: Optional[str] = None
