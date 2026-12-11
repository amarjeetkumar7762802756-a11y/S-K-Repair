"""Debug booking creation directly via DB"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
load_dotenv()

from app.database.db import SessionLocal
from app.database.models import Customer, Booking, RepairLog, Service
from datetime import datetime

db = SessionLocal()

try:
    # Check service exists
    svc = db.query(Service).filter(Service.id == 1).first()
    print(f"Service 1: {svc.name if svc else 'NOT FOUND'}")

    # Check existing customers
    count = db.query(Customer).count()
    print(f"Customers in DB: {count}")

    # Try creating manually
    phone = "9555666999"
    customer = db.query(Customer).filter(Customer.phone == phone).first()
    if not customer:
        customer = Customer(name="Debug Test", phone=phone, email=None, address=None)
        db.add(customer)
        db.flush()
    print(f"Customer ID: {customer.id}")

    today = datetime.now().strftime("%Y%m%d")
    cnt = db.query(Booking).filter(Booking.job_number.like(f"SKR-{today}-%")).count()
    jn = f"SKR-{today}-{cnt+1:04d}"
    print(f"Job Number: {jn}")

    booking = Booking(
        job_number="SKR-DEBUG-0001",
        customer_id=customer.id,
        service_id=1,
        phone_brand="Samsung",
        phone_model="Galaxy A54",
        issue_detail="Test",
        booking_type="walkin",
        pickup_address=None,
        drop_address=None,
        preferred_date=None,
        preferred_time="10:00 AM",
        advance_paid=0,
    )
    db.add(booking)
    db.flush()
    print(f"Booking created: {booking.id}")

    log = RepairLog(booking_id=booking.id, stage="Pending", notes="Debug test")
    db.add(log)
    db.commit()
    print("COMMIT OK - Booking flow works!")

    # Cleanup
    db.delete(log)
    db.delete(booking)
    db.commit()
    print("Cleanup done")

except Exception as e:
    db.rollback()
    print(f"ERROR: {type(e).__name__}: {e}")
finally:
    db.close()
