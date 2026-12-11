"""
S.K Repair — Quick launcher
Run:  python run.py
"""
import uvicorn

if __name__ == "__main__":
    print("\n🔧 S.K Repair is starting...")
    print("📌 Open your browser at: http://localhost:8000\n")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
