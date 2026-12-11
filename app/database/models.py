"""
S.K Repair — SQLAlchemy ORM Models (PostgreSQL)
All tables for the repair shop system.
"""
from datetime import datetime, date
from typing import Optional
from sqlalchemy import (
    Integer, String, Float, Text, DateTime, Date,
    ForeignKey, CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.db import Base


# ─── Customers ───────────────────────────────────────────
class Customer(Base):
    __tablename__ = "customers"

    id:         Mapped[int]           = mapped_column(Integer, primary_key=True, autoincrement=True)
    name:       Mapped[str]           = mapped_column(String(100), nullable=False)
    phone:      Mapped[str]           = mapped_column(String(20), nullable=False, unique=True)
    email:      Mapped[str | None]    = mapped_column(String(100))
    address:    Mapped[str | None]    = mapped_column(Text)
    created_at: Mapped[datetime]      = mapped_column(DateTime, server_default=func.now())

    bookings: Mapped[list["Booking"]] = relationship("Booking", back_populates="customer")


# ─── Services ────────────────────────────────────────────
class Service(Base):
    __tablename__ = "services"

    id:          Mapped[int]          = mapped_column(Integer, primary_key=True, autoincrement=True)
    name:        Mapped[str]          = mapped_column(String(100), nullable=False)
    description: Mapped[str | None]   = mapped_column(Text)

    pricing:  Mapped[list["Pricing"]] = relationship("Pricing", back_populates="service")
    bookings: Mapped[list["Booking"]] = relationship("Booking", back_populates="service")


# ─── Pricing ─────────────────────────────────────────────
class Pricing(Base):
    __tablename__ = "pricing"

    id:         Mapped[int]   = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_id: Mapped[int]   = mapped_column(Integer, ForeignKey("services.id"), nullable=False)
    brand:      Mapped[str]   = mapped_column(String(50), nullable=False)
    model:      Mapped[str]   = mapped_column(String(100), nullable=False)
    min_price:  Mapped[float] = mapped_column(Float, nullable=False)
    max_price:  Mapped[float] = mapped_column(Float, nullable=False)

    service: Mapped["Service"] = relationship("Service", back_populates="pricing")


# ─── Bookings ────────────────────────────────────────────
class Booking(Base):
    __tablename__ = "bookings"

    id:             Mapped[int]         = mapped_column(Integer, primary_key=True, autoincrement=True)
    job_number:     Mapped[str]         = mapped_column(String(30), nullable=False, unique=True)
    customer_id:    Mapped[int]         = mapped_column(Integer, ForeignKey("customers.id"), nullable=False)
    service_id:     Mapped[int]         = mapped_column(Integer, ForeignKey("services.id"), nullable=False)
    phone_brand:    Mapped[str]         = mapped_column(String(50), nullable=False)
    phone_model:    Mapped[str]         = mapped_column(String(100), nullable=False)
    issue_detail:   Mapped[str | None]  = mapped_column(Text)
    booking_type:   Mapped[str]         = mapped_column(String(10), nullable=False)
    pickup_address: Mapped[str | None]  = mapped_column(Text)
    drop_address:   Mapped[str | None]  = mapped_column(Text)
    preferred_date: Mapped[str | None]  = mapped_column(Text, nullable=True)
    preferred_time: Mapped[str | None]  = mapped_column(Text)
    status:         Mapped[str]         = mapped_column(String(30), nullable=False, default="Pending")
    advance_paid:   Mapped[float]       = mapped_column(Float, default=0)
    total_amount:   Mapped[float]       = mapped_column(Float, default=0)
    created_at:     Mapped[datetime]    = mapped_column(DateTime, server_default=func.now())
    updated_at:     Mapped[datetime]    = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    customer:    Mapped["Customer"]         = relationship("Customer", back_populates="bookings")
    service:     Mapped["Service"]          = relationship("Service",  back_populates="bookings")
    repair_logs: Mapped[list["RepairLog"]]  = relationship("RepairLog",  back_populates="booking")
    payments:    Mapped[list["Payment"]]    = relationship("Payment",     back_populates="booking")
    pickup_drop: Mapped[list["PickupDrop"]] = relationship("PickupDrop",  back_populates="booking")


# ─── Repair Logs ─────────────────────────────────────────
class RepairLog(Base):
    __tablename__ = "repair_logs"

    id:         Mapped[int]          = mapped_column(Integer, primary_key=True, autoincrement=True)
    booking_id: Mapped[int]          = mapped_column(Integer, ForeignKey("bookings.id"), nullable=False)
    stage:      Mapped[str]          = mapped_column(String(30), nullable=False)
    notes:      Mapped[str | None]   = mapped_column(Text)
    updated_by: Mapped[str]          = mapped_column(String(50), default="Technician")
    logged_at:  Mapped[datetime]     = mapped_column(DateTime, server_default=func.now())

    booking: Mapped["Booking"] = relationship("Booking", back_populates="repair_logs")


# ─── Payments ────────────────────────────────────────────
class Payment(Base):
    __tablename__ = "payments"

    id:             Mapped[int]          = mapped_column(Integer, primary_key=True, autoincrement=True)
    booking_id:     Mapped[int]          = mapped_column(Integer, ForeignKey("bookings.id"), nullable=False)
    amount:         Mapped[float]        = mapped_column(Float, nullable=False)
    payment_type:   Mapped[str]          = mapped_column(String(20), nullable=False)
    payment_method: Mapped[str]          = mapped_column(String(20), nullable=False)
    transaction_id: Mapped[str | None]   = mapped_column(String(100))
    qr_code_path:   Mapped[str | None]   = mapped_column(String(200))
    status:         Mapped[str]          = mapped_column(String(20), nullable=False, default="pending")
    paid_at:        Mapped[datetime]     = mapped_column(DateTime, server_default=func.now())

    booking: Mapped["Booking"] = relationship("Booking", back_populates="payments")


# ─── Pickup / Drop Requests ──────────────────────────────
class PickupDrop(Base):
    __tablename__ = "pickup_drop_requests"

    id:           Mapped[int]          = mapped_column(Integer, primary_key=True, autoincrement=True)
    booking_id:   Mapped[int]          = mapped_column(Integer, ForeignKey("bookings.id"), nullable=False)
    request_type: Mapped[str]          = mapped_column(String(10), nullable=False)
    address:      Mapped[str]          = mapped_column(Text, nullable=False)
    scheduled_at: Mapped[str | None]   = mapped_column(String(50))
    status:       Mapped[str]          = mapped_column(String(20), nullable=False, default="Pending")
    created_at:   Mapped[datetime]     = mapped_column(DateTime, server_default=func.now())

    booking: Mapped["Booking"] = relationship("Booking", back_populates="pickup_drop")
