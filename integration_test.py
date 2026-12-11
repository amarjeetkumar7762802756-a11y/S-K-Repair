"""
S.K Repair — Integration Test
Tests all frontend-backend connections end to end.
Run: python integration_test.py
"""
import urllib.request
import json

BASE = "http://localhost:8000"

def get(path):
    r = urllib.request.urlopen(BASE + path, timeout=10)
    return json.loads(r.read())

def post(path, data, headers=None):
    body = json.dumps(data).encode()
    h = {'Content-Type': 'application/json'}
    if headers:
        h.update(headers)
    req = urllib.request.Request(BASE + path, data=body, headers=h, method='POST')
    r = urllib.request.urlopen(req, timeout=15)
    return json.loads(r.read())

def get_page(path):
    r = urllib.request.urlopen(BASE + path, timeout=10)
    return r.status

def admin_get(path):
    req = urllib.request.Request(BASE + path, headers={'x-admin-secret': 'skrepair-admin-2024'})
    return json.loads(urllib.request.urlopen(req, timeout=10).read())

print("\n" + "="*55)
print("  S.K Repair — Integration Test")
print("="*55)

passed = 0
failed = 0

def check(label, fn):
    global passed, failed
    try:
        result = fn()
        print(f"  ✅ {label}: {result}")
        passed += 1
    except Exception as e:
        print(f"  ❌ {label}: {e}")
        failed += 1

# ── HTML Pages ──────────────────────────────────────────
print("\n📄 HTML Pages (Frontend)")
check("GET /",            lambda: f"HTTP {get_page('/')}")
check("GET /booking",     lambda: f"HTTP {get_page('/booking')}")
check("GET /tracking",    lambda: f"HTTP {get_page('/tracking')}")
check("GET /services",    lambda: f"HTTP {get_page('/services')}")
check("GET /pickup-drop", lambda: f"HTTP {get_page('/pickup-drop')}")
check("GET /admin",       lambda: f"HTTP {get_page('/admin')}")

# ── Static Files ─────────────────────────────────────────
print("\n📁 Static Files (CSS + JS)")
check("style.css", lambda: f"HTTP {urllib.request.urlopen(BASE+'/static/css/style.css',timeout=5).status}")
check("app.js",    lambda: f"HTTP {urllib.request.urlopen(BASE+'/static/js/app.js',timeout=5).status}")

# ── Pricing APIs ─────────────────────────────────────────
print("\n💰 Pricing APIs")
check("GET /api/pricing/brands",   lambda: f"{len(get('/api/pricing/brands'))} brands")
check("GET /api/pricing/services", lambda: f"{len(get('/api/pricing/services'))} services")
check("GET /api/pricing/models/Samsung", lambda: f"{len(get('/api/pricing/models/Samsung'))} models")
check("GET /api/pricing/models/Apple",   lambda: f"{len(get('/api/pricing/models/Apple'))} models")
check("GET /api/pricing/estimate (Samsung A54 Screen)", lambda: get('/api/pricing/estimate?brand=Samsung&model=Galaxy+A54&service_id=1')['estimate_text'])
check("GET /api/pricing/estimate (iPhone 15)",          lambda: get('/api/pricing/estimate?brand=Apple&model=iPhone+15&service_id=1')['estimate_text'])
check("GET /api/pricing/all",      lambda: f"{len(get('/api/pricing/all'))} rows")

# ── Booking Flow ─────────────────────────────────────────
print("\n📅 Booking Flow (Full lifecycle)")
bk_data = None

def create_booking():
    global bk_data
    bk_data = post('/api/booking/create', {
        'name': 'Amar Singh',
        'phone': '9800099999',
        'service_id': 1,
        'phone_brand': 'Samsung',
        'phone_model': 'Galaxy A54',
        'booking_type': 'walkin',
        'issue_detail': 'Screen cracked',
        'advance_amount': 300,
        'preferred_date': '2026-11-20',
        'preferred_time': '10:00 AM - 11:00 AM'
    })
    return bk_data['job_number']

check("POST /api/booking/create", create_booking)

if bk_data:
    jn = bk_data['job_number']
    check("GET  /api/tracking/{job}",    lambda: get(f'/api/tracking/{jn}')['current_status'])
    check("POST /api/tracking/update",   lambda: post('/api/tracking/update', {'job_number': jn, 'status': 'Repairing', 'notes': 'Started'})['new_status'])
    check("POST /api/tracking/update (Testing)", lambda: post('/api/tracking/update', {'job_number': jn, 'status': 'Testing', 'notes': 'QC check'})['new_status'])
    check("GET  /api/tracking/{job} (verify stage)", lambda: f"stage={get(f'/api/tracking/{jn}')['current_stage_index']}/3")
    check("GET  /api/booking/details",   lambda: f"{get(f'/api/booking/details/{jn}')['service']} | {get(f'/api/booking/details/{jn}')['status']}")
    check("POST /api/qr/generate",       lambda: post('/api/qr/generate', {'job_number': jn, 'amount': 300, 'description': 'Advance'})['file_url'])
    check("POST /api/pickup-drop/request", lambda: post('/api/pickup-drop/request', {'job_number': jn, 'request_type': 'pickup', 'address': '123 Main Street'})['message'])
    check("GET  /api/pickup-drop/status",  lambda: f"{len(get(f'/api/pickup-drop/status/{jn}'))} requests")

# ── Admin ─────────────────────────────────────────────────
print("\n🔐 Admin APIs")
check("GET /api/admin/dashboard", lambda: f"bookings={admin_get('/api/admin/dashboard')['total_bookings']} revenue=Rs.{admin_get('/api/admin/dashboard')['total_revenue']}")
check("GET /api/admin/bookings",  lambda: f"{len(admin_get('/api/admin/bookings'))} bookings")

# ── Summary ───────────────────────────────────────────────
print("\n" + "="*55)
print(f"  PASSED: {passed}  |  FAILED: {failed}")
print("  ✅ All frontend-backend integrations verified!" if failed == 0 else f"  ⚠️  {failed} test(s) failed — check above")
print("="*55 + "\n")
