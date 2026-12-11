import urllib.request, json, urllib.parse

BASE = "http://localhost:8000"
H    = {"x-admin-secret": "skrepair-admin-2024"}

def api(path, method="GET"):
    req = urllib.request.Request(BASE + path, data=b"" if method=="POST" else None, headers=H, method=method)
    try:
        r = urllib.request.urlopen(req, timeout=12)
        return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())

print("=== ADMIN UPDATE STATUS TEST ===")
_, books = api("/api/admin/bookings")
jn = books[0]["job_number"]
print(f"Job: {jn}  Current status: {books[0]['status']}")

statuses = ["Repairing", "Testing", "Ready for Pickup", "Completed"]
for st in statuses:
    path = f"/api/admin/update-status?job_number={urllib.parse.quote(jn)}&status={urllib.parse.quote(st)}&notes=Test+{st.replace(' ','_')}"
    code, res = api(path, method="POST")
    print(f"  {st}: HTTP {code} -> {res}")

print("=== DONE ===")
