"""
S.K Repair — Main FastAPI application entry point.
Run with:  uvicorn app.main:app --reload
"""
import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware

from app.database.db import init_db, engine, Base, SessionLocal
from app.routers import booking, tracking, pricing, pickup_drop, admin, qr

# ─── App setup ──────────────────────────────────────────
app = FastAPI(
    title="S.K Repair",
    description="Phone Repair Shop — Online Booking, Tracking & Payments",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Static files & templates ───────────────────────────
BASE_DIR = os.path.dirname(__file__)
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# ─── Routers ────────────────────────────────────────────
app.include_router(booking.router)
app.include_router(tracking.router)
app.include_router(pricing.router)
app.include_router(pickup_drop.router)
app.include_router(admin.router)
app.include_router(qr.router)

# ─── DB Init & Seed on startup ──────────────────────────
@app.on_event("startup")
def startup():
    try:
        init_db()
        _seed_data()
    except Exception as e:
        print(f"[DB] Startup warning: {e}")


def _seed_data():
    """Insert default services and pricing if tables are empty."""
    from app.database.models import Service, Pricing
    db = SessionLocal()
    try:
        if db.query(Service).count() > 0:
            return  # already seeded

        services = [
            Service(id=1, name="Screen Replacement",  description="Replace cracked or damaged display"),
            Service(id=2, name="Battery Replacement", description="Replace old or swollen battery"),
            Service(id=3, name="Charging Port Repair",description="Fix loose or non-working charging port"),
            Service(id=4, name="Water Damage Repair", description="Clean and repair water/moisture damage"),
            Service(id=5, name="Software Fixing",     description="Factory reset, flashing, virus removal"),
        ]
        db.add_all(services)
        db.flush()

        pricing = [
            # Samsung
            Pricing(service_id=1,brand="Samsung",model="Galaxy A54",min_price=2500,max_price=3500),
            Pricing(service_id=1,brand="Samsung",model="Galaxy A34",min_price=2000,max_price=3000),
            Pricing(service_id=1,brand="Samsung",model="Galaxy M34",min_price=1800,max_price=2500),
            Pricing(service_id=1,brand="Samsung",model="Galaxy S23",min_price=5000,max_price=7000),
            Pricing(service_id=2,brand="Samsung",model="Galaxy A54",min_price=800, max_price=1200),
            Pricing(service_id=2,brand="Samsung",model="Galaxy A34",min_price=700, max_price=1100),
            Pricing(service_id=2,brand="Samsung",model="Galaxy M34",min_price=600, max_price=900),
            Pricing(service_id=2,brand="Samsung",model="Galaxy S23",min_price=1200,max_price=1800),
            Pricing(service_id=3,brand="Samsung",model="Galaxy A54",min_price=400, max_price=700),
            Pricing(service_id=4,brand="Samsung",model="Galaxy A54",min_price=800, max_price=1500),
            Pricing(service_id=5,brand="Samsung",model="Galaxy A54",min_price=300, max_price=600),
            # Vivo
            Pricing(service_id=1,brand="Vivo",model="V29",  min_price=2200,max_price=3200),
            Pricing(service_id=1,brand="Vivo",model="V27",  min_price=2000,max_price=2800),
            Pricing(service_id=1,brand="Vivo",model="Y100", min_price=1500,max_price=2200),
            Pricing(service_id=2,brand="Vivo",model="V29",  min_price=700, max_price=1000),
            Pricing(service_id=2,brand="Vivo",model="V27",  min_price=600, max_price=900),
            Pricing(service_id=2,brand="Vivo",model="Y100", min_price=500, max_price=800),
            Pricing(service_id=3,brand="Vivo",model="V29",  min_price=400, max_price=650),
            Pricing(service_id=4,brand="Vivo",model="V29",  min_price=700, max_price=1300),
            Pricing(service_id=5,brand="Vivo",model="V29",  min_price=300, max_price=500),
            # Realme
            Pricing(service_id=1,brand="Realme",model="Realme 11 Pro",min_price=2000,max_price=3000),
            Pricing(service_id=1,brand="Realme",model="Realme C55",   min_price=1500,max_price=2200),
            Pricing(service_id=1,brand="Realme",model="Narzo 60",     min_price=1800,max_price=2600),
            Pricing(service_id=2,brand="Realme",model="Realme 11 Pro",min_price=600, max_price=900),
            Pricing(service_id=2,brand="Realme",model="Realme C55",   min_price=500, max_price=750),
            Pricing(service_id=3,brand="Realme",model="Realme 11 Pro",min_price=350, max_price=600),
            Pricing(service_id=4,brand="Realme",model="Realme 11 Pro",min_price=600, max_price=1200),
            Pricing(service_id=5,brand="Realme",model="Realme 11 Pro",min_price=300, max_price=500),
            # Redmi
            Pricing(service_id=1,brand="Redmi",model="Note 13 Pro",min_price=2000,max_price=3000),
            Pricing(service_id=1,brand="Redmi",model="Note 12",    min_price=1600,max_price=2400),
            Pricing(service_id=1,brand="Redmi",model="Redmi 12C",  min_price=1200,max_price=1800),
            Pricing(service_id=2,brand="Redmi",model="Note 13 Pro",min_price=600, max_price=900),
            Pricing(service_id=2,brand="Redmi",model="Note 12",    min_price=500, max_price=800),
            Pricing(service_id=2,brand="Redmi",model="Redmi 12C",  min_price=450, max_price=700),
            Pricing(service_id=3,brand="Redmi",model="Note 13 Pro",min_price=350, max_price=600),
            Pricing(service_id=4,brand="Redmi",model="Note 13 Pro",min_price=600, max_price=1200),
            Pricing(service_id=5,brand="Redmi",model="Note 13 Pro",min_price=300, max_price=500),
        ]
        db.add_all(pricing)
        db.commit()
        print("[DB] Seed data inserted (services + pricing).")
    except Exception as e:
        db.rollback()
        print(f"[DB] Seed skipped: {e}")
    finally:
        db.close()


# ─── HTML Page Routes ───────────────────────────────────
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/booking")
def booking_page(request: Request):
    return templates.TemplateResponse(request=request, name="booking.html")

@app.get("/tracking")
def tracking_page(request: Request):
    return templates.TemplateResponse(request=request, name="tracking.html")

@app.get("/services")
def services_page(request: Request):
    return templates.TemplateResponse(request=request, name="services.html")

@app.get("/pickup-drop")
def pickup_drop_page(request: Request):
    return templates.TemplateResponse(request=request, name="pickup_drop.html")

@app.get("/admin")
def admin_page(request: Request):
    return templates.TemplateResponse(request=request, name="admin.html")
