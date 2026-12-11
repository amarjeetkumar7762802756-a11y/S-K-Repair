import urllib.request, json

B = "http://localhost:8000"

def get(path):
    return json.loads(urllib.request.urlopen(B + path, timeout=10).read())

def post(path, data):
    body = json.dumps(data).encode()
    req = urllib.request.Request(B + path, data=body, headers={"Content-Type": "application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(req, timeout=15).read())

def admin_get(path):
    req = urllib.request.Request(B + path, headers={"x-admin-secret": "skrepair-admin-2024"})
    return json.loads(urllib.request.urlopen(req, timeout=10).read())

p = 0; f = 0
def ok(label, val):
    global p; p += 1; print(f"  OK  {label}: {val}")
def fail(label, err):
    global f; f += 1; print(f"  ERR {label}: {err}")
def test(label, fn):
    try: ok(label, fn())
    except Exception as e: fail(label, e)

print("\n" + "="*55)
print("  S.K Repair — Integration Test")
print("="*55)

print("\nHTML PAGES")
for pg in ["/", "/booking", "/tracking", "/services", "/pickup-drop", "/admin"]:
    test(f"GET {pg}", lambda pg=pg: f"HTTP {urllib.request.urlopen(B+pg, timeout=8).status}")

print("\nSTATIC FILES")
test("style.css", lambda: urllib.request.urlopen(B+"/static/css/style.css", timeout=5).status)
test("app.js",    lambda: urllib.request.urlopen(B+"/static/js/app.js", timeout=5).status)

print("\nPRICING APIs")
test("brands",          lambda: f"{len(get('/api/pricing/brands'))} brands -> {get('/api/pricing/brands')}")
test("services",        lambda: f"{len(get('/api/pricing/services'))} services")
test("models/Samsung",  lambda: f"{len(get('/api/pricing/models/Samsung'))} models")
test("models/Apple",    lambda: f"{len(get('/api/pricing/models/Apple'))} models")
test("models/Vivo",     lambda: f"{len(get('/api/pricing/models/Vivo'))} models")
test("estimate Samsung A54", lambda: get("/api/pricing/estimate?brand=Samsung&model=Galaxy+A54&service_id=1")["estimate_text"])
test("estimate iPhone 15",   lambda: get("/api/pricing/estimate?brand=Apple&model=iPhone+15&service_id=1")["estimate_text"])
test("pricing/all",     lambda: f"{len(get('/api/pricing/all'))} rows")

print("\nBOOKING FLOW")
bk = [None]
def create():
    bk[0] = post("/api/booking/create", {
        "name": "Amar Singh", "phone": "9800011122",
        "service_id": 1, "phone_brand": "Samsung", "phone_model": "Galaxy A54",
        "booking_type": "walkin", "issue_detail": "Screen cracked",
        "advance_amount": 300, "preferred_date": "2026-11-20",
        "preferred_time": "10:00 AM - 11:00 AM"
    })
    return bk[0]["job_number"]
test("POST /api/booking/create", create)

if bk[0]:
    jn = bk[0]["job_number"]
    test("GET  /api/tracking/{job}",     lambda: get(f"/api/tracking/{jn}")["current_status"])
    test("POST /api/tracking/update Repairing", lambda: post("/api/tracking/update", {"job_number": jn, "status": "Repairing", "notes": "Started"})["new_status"])
    test("POST /api/tracking/update Testing",   lambda: post("/api/tracking/update", {"job_number": jn, "status": "Testing", "notes": "QC"})["new_status"])
    test("GET  /api/tracking stage verify",      lambda: f"stage {get(f'/api/tracking/{jn}')['current_stage_index']}/3 logs={len(get(f'/api/tracking/{jn}')['logs'])}")
    test("GET  /api/booking/details",    lambda: f"{get(f'/api/booking/details/{jn}')['service']} | {get(f'/api/booking/details/{jn}')['status']} | date={get(f'/api/booking/details/{jn}')['preferred_date']}")
    test("POST /api/qr/generate",        lambda: post("/api/qr/generate", {"job_number": jn, "amount": 300, "description": "Advance"})["file_url"])
    test("POST /api/pickup-drop/request",lambda: post("/api/pickup-drop/request", {"job_number": jn, "request_type": "pickup", "address": "123 Main St"})["message"])
    test("GET  /api/pickup-drop/status", lambda: f"{len(get(f'/api/pickup-drop/status/{jn}'))} requests")

print("\nADMIN APIs")
test("GET /api/admin/dashboard", lambda: f"bookings={admin_get('/api/admin/dashboard')['total_bookings']} pending={admin_get('/api/admin/dashboard')['pending']} revenue=Rs.{admin_get('/api/admin/dashboard')['total_revenue']}")
test("GET /api/admin/bookings",  lambda: f"{len(admin_get('/api/admin/bookings'))} bookings in list")

print("\n" + "="*55)
print(f"  PASSED: {p}  |  FAILED: {f}")
if f == 0:
    print("  ALL TESTS PASSED - Frontend + Backend Integrated!")
else:
    print(f"  {f} test(s) failed")
print("="*55 + "\n")
