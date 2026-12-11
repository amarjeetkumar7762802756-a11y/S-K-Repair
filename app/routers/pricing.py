"""
Services & pricing router — list services, brands, models, estimate price.
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import distinct
from app.database.db import get_db
from app.database.models import Service, Pricing

router = APIRouter(prefix="/api/pricing", tags=["Pricing"])


@router.get("/services")
def list_services(db: Session = Depends(get_db)):
    rows = db.query(Service).all()
    return [{"id": s.id, "name": s.name, "description": s.description} for s in rows]


@router.get("/brands")
def list_brands(db: Session = Depends(get_db)):
    rows = db.query(distinct(Pricing.brand)).order_by(Pricing.brand).all()
    return [r[0] for r in rows]


@router.get("/models/{brand}")
def list_models(brand: str, db: Session = Depends(get_db)):
    rows = db.query(distinct(Pricing.model)).filter(Pricing.brand == brand).order_by(Pricing.model).all()
    return [r[0] for r in rows]


@router.get("/estimate")
def estimate_price(brand: str, model: str, service_id: int, db: Session = Depends(get_db)):
    row = (
        db.query(Pricing, Service)
        .join(Service, Service.id == Pricing.service_id)
        .filter(Pricing.brand == brand, Pricing.model == model, Pricing.service_id == service_id)
        .first()
    )
    if not row:
        raise HTTPException(
            status_code=404,
            detail="No pricing available for this combination. Contact us for a custom quote."
        )
    p, s = row
    return {
        "brand": brand,
        "model": model,
        "service": s.name,
        "min_price": p.min_price,
        "max_price": p.max_price,
        "estimate_text": f"₹{int(p.min_price)} – ₹{int(p.max_price)}"
    }


@router.get("/all")
def all_pricing(db: Session = Depends(get_db)):
    rows = (
        db.query(Pricing, Service)
        .join(Service, Service.id == Pricing.service_id)
        .order_by(Service.id, Pricing.brand, Pricing.model)
        .all()
    )
    return [
        {
            "service":   s.name,
            "brand":     p.brand,
            "model":     p.model,
            "min_price": p.min_price,
            "max_price": p.max_price,
        }
        for p, s in rows
    ]
