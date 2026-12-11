"""
S.K Repair — Quick database check script
Run: python check_db.py
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine("DATABASE_URL")

print("\n" + "="*50)
print("  S.K Repair — Database Check")
print("="*50)

with engine.connect() as conn:

    # 1. Connection test
    result = conn.execute(text("SELECT version()")).fetchone()
    print(f"\n✅ Connected! PostgreSQL: {[0][:40]}...")

    # 2. Tables list
    tables = conn.execute(text("""
        SELECT table_name FROM information_schema.tables
        WHERE table_schema = 'public'
        ORDER BY table_name
    """)).fetchall()
    print(f"\n📋 Tables found ({len(tables)}):")
    for t in tables:
        count = conn.execute(text(f"SELECT COUNT(*) FROM {t[0]}")).scalar()
        print(f"   • {t[0]:<30} {count} rows")

    # 3. Services
    print("\n🔧 Services:")
    rows = conn.execute(text("SELECT id, name FROM services ORDER BY id")).fetchall()
    if rows:
        for r in rows:
            print(f"   {r[0]}. {r[1]}")
    else:
        print("   ⚠️  No services found — seed data missing!")

    # 4. Pricing sample
    print("\n💰 Pricing (first 5 rows):")
    rows = conn.execute(text("""
        SELECT s.name, p.brand, p.model, p.min_price, p.max_price
        FROM pricing p JOIN services s ON s.id = p.service_id
        LIMIT 5
    """)).fetchall()
    if rows:
        for r in rows:
            print(f"   {r[1]} {r[2]} — {r[0]}: ₹{int(r[3])}–₹{int(r[4])}")
    else:
        print("   ⚠️  No pricing data found!")

    # 5. Recent bookings
    print("\n📅 Recent Bookings (last 5):")
    rows = conn.execute(text("""
        SELECT b.job_number, c.name, c.phone, b.status, b.created_at
        FROM bookings b JOIN customers c ON c.id = b.customer_id
        ORDER BY b.created_at DESC LIMIT 5
    """)).fetchall()
    if rows:
        for r in rows:
            print(f"   {r[0]} | {r[1]} | {r[2]} | {r[3]}")
    else:
        print("   (No bookings yet)")

print("\n" + "="*50 + "\n")
