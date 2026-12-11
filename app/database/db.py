"""
S.K Repair — Database configuration
Primary: PostgreSQL (Supabase) via DATABASE_URL in .env
Fallback: SQLite local file (skrepair.db) when Supabase is offline
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# ── Load .env ────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

POSTGRES_URL = os.getenv("DATABASE_URL", "")
SQLITE_URL   = f"sqlite:///{os.path.join(BASE_DIR, 'skrepair.db')}"

# ── Try PostgreSQL first, fall back to SQLite ────────────
def _make_engine():
    if POSTGRES_URL:
        try:
            pg_engine = create_engine(
                POSTGRES_URL,
                pool_pre_ping=True,
                pool_size=5,
                max_overflow=10,
                connect_args={"connect_timeout": 5}
            )
            # Test connection
            with pg_engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("[DB] Connected to PostgreSQL (Supabase)")
            return pg_engine, "postgresql"
        except Exception as e:
            print(f"[DB] PostgreSQL unavailable ({e.__class__.__name__}). Switching to SQLite.")

    # SQLite fallback
    sqlite_engine = create_engine(
        SQLITE_URL,
        connect_args={"check_same_thread": False}
    )
    print(f"[DB] Using SQLite: {SQLITE_URL}")
    return sqlite_engine, "sqlite"

engine, DB_TYPE = _make_engine()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

# ── Base class ───────────────────────────────────────────
class Base(DeclarativeBase):
    pass

# ── FastAPI dependency ───────────────────────────────────
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ── Startup init ─────────────────────────────────────────
def init_db():
    from app.database import models  # noqa
    Base.metadata.create_all(bind=engine)
    print(f"[DB] Tables created/verified ({DB_TYPE})")
