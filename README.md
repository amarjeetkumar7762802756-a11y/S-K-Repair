# 🔧 S.K Repair — Phone Repair Shop Web App

A full-stack web application for a phone repair shop with online booking, live repair tracking, UPI QR payments, price estimator, and pickup/drop service.

---

## ✨ Features

| Feature | Details |
|---|---|
| 📅 Online Booking | Customer fills form, gets a job number instantly |
| 💳 Advance Token + QR | UPI QR code generated on booking confirmation |
| 💰 Price Estimator | Select brand → model → issue → get ₹ estimate |
| 🔍 Live Repair Tracking | 4-stage tracker: Pending → Repairing → Testing → Ready |
| 🛵 Pickup & Drop | Request doorstep pickup or delivery |
| 💬 WhatsApp + Call | Floating buttons on every page |
| 🔐 Admin Dashboard | Update repair status, view all bookings, set amounts |

---

## 🛠 Tech Stack

- **Backend:** Python 3.11+, FastAPI, SQLite
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Templates:** Jinja2
- **QR Code:** `qrcode` + `Pillow`
- **Server:** Uvicorn

---

## 🚀 Setup & Run

### 1. Create & activate virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the server

```bash
uvicorn app.main:app --reload
```

### 4. Open in browser

```
http://localhost:8000
```

---

## 📁 Project Structure

```
S.K Repair/
├── app/
│   ├── main.py                  # FastAPI app entry point
│   ├── database/
│   │   ├── schema.sql           # SQLite schema + seed data
│   │   └── db.py                # DB connection helper
│   ├── models/
│   │   └── schemas.py           # Pydantic request/response models
│   ├── routers/
│   │   ├── booking.py           # Booking creation & payment
│   │   ├── tracking.py          # Live repair tracking
│   │   ├── pricing.py           # Services, brands, estimate
│   │   ├── pickup_drop.py       # Pickup/drop requests
│   │   ├── qr.py                # UPI QR code generation
│   │   └── admin.py             # Admin dashboard APIs
│   ├── templates/
│   │   ├── base.html            # Navbar, footer, floating buttons
│   │   ├── index.html           # Home page
│   │   ├── booking.html         # Booking form + QR confirmation
│   │   ├── tracking.html        # Live tracking page
│   │   ├── services.html        # Services + price table + calculator
│   │   ├── pickup_drop.html     # Pickup/drop request page
│   │   └── admin.html           # Admin dashboard
│   └── static/
│       ├── css/style.css        # Global styles
│       ├── js/calculator.js     # Shared JS utilities
│       └── qrcodes/             # Generated QR images stored here
├── requirements.txt
├── skrepair.db                  # SQLite database (auto-created on first run)
└── README.md
```

---

## 📱 Pages

| URL | Page |
|---|---|
| `/` | Home — hero, services, how it works, quick calculator |
| `/booking` | Book a repair form |
| `/tracking` | Track repair by job number |
| `/services` | Full service list, price table, calculator |
| `/pickup-drop` | Request pickup or delivery |
| `/admin` | Admin dashboard (password protected) |

---

## 🔑 Admin Access

Default admin password: `skrepair-admin-2024`

**Change this in `app/routers/admin.py`** before going live:
```python
ADMIN_SECRET = "your-strong-password-here"
```

---

## 💳 UPI Setup

Update your UPI ID in `app/routers/qr.py`:
```python
SHOP_UPI_ID = "yourname@upi"    # your real UPI ID
SHOP_NAME   = "S.K Repair"
```

---

## 📞 Contact Info Setup

Replace placeholder phone numbers in `app/templates/base.html`:
```
+919999999999  →  your real phone number
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/booking/create` | Create a new booking |
| GET | `/api/booking/details/{job_number}` | Get booking details |
| POST | `/api/booking/pay` | Record a payment |
| GET | `/api/tracking/{job_number}` | Track repair status |
| POST | `/api/tracking/update` | Update repair stage (admin) |
| GET | `/api/pricing/services` | List all services |
| GET | `/api/pricing/brands` | List phone brands |
| GET | `/api/pricing/models/{brand}` | List models for a brand |
| GET | `/api/pricing/estimate` | Get price estimate |
| GET | `/api/pricing/all` | Full price list |
| POST | `/api/pickup-drop/request` | Submit pickup/drop request |
| GET | `/api/pickup-drop/status/{job_number}` | Check pickup status |
| POST | `/api/qr/generate` | Generate UPI QR code |
| GET | `/api/qr/receipt/{job_number}` | Get QR for a booking |
| GET | `/api/admin/dashboard` | Dashboard stats |
| GET | `/api/admin/bookings` | All bookings list |
| POST | `/api/admin/set-amount/{job_number}` | Set total repair cost |

Interactive API docs: `http://localhost:8000/docs`

---

## 📋 Supported Brands & Models

| Brand | Models |
|---|---|
| Samsung | Galaxy A54, A34, M34, S23 |
| Vivo | V29, V27, Y100 |
| Realme | 11 Pro, C55, Narzo 60 |
| Redmi | Note 13 Pro, Note 12, 12C |

> Add more brands/models via the `pricing` table in `schema.sql`

---

*Built with FastAPI + SQLite + HTML/CSS/JS*
