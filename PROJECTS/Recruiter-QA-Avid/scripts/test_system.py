import sys
import os
import io
import openpyxl

# Add root directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from backend.app import app

def test_full_system():
    client = TestClient(app)
    print("=" * 60)
    print("   RUNNING FULL SYSTEM INTEGRATION TESTS FOR AVID AI")
    print("=" * 60)

    # 1. Test Health Endpoint
    print("\n[1] Testing /api/health...")
    res = client.get("/api/health")
    assert res.status_code == 200, f"Expected 200, got {res.status_code}"
    health_data = res.json()
    print("    Health Response:", health_data)
    assert health_data["status"] == "healthy"

    # 2. Test Chat Endpoint (Recruiter Query with MongoDB Event Logging)
    print("\n[2] Testing /api/chat (AVID AI Recruiter Query)...")
    chat_payload = {
        "message": "What is Alex's experience with Python, Pandas, and MongoDB?",
        "session_id": "test_session_123",
        "recruiter_name": "Test Recruiter",
        "company": "Top Talent Partners"
    }
    chat_res = client.post("/api/chat", json=chat_payload)
    assert chat_res.status_code == 200, f"Expected 200, got {chat_res.status_code}"
    chat_data = chat_res.json()
    print("    Category Detected :", chat_data["classification"]["category"])
    print("    Visitor Persona   :", chat_data["classification"]["visitor_type"])
    print("    Latency           :", chat_data["latency_ms"], "ms")
    print("    AI Response       :", chat_data["response"][:80] + "...")
    assert chat_data["classification"]["category"] == "Skills & Tech Stack"

    # 3. Test Project-Specific Query
    print("\n[3] Testing /api/chat with Project Architecture Query...")
    proj_payload = {
        "message": "How does the AVID AI Recruiter Analytics architecture work?",
        "session_id": "test_session_123"
    }
    proj_res = client.post("/api/chat", json=proj_payload)
    assert proj_res.status_code == 200
    proj_data = proj_res.json()
    print("    Project Topic :", proj_data["classification"]["project_topic"])
    print("    Category      :", proj_data["classification"]["category"])
    assert "AVID" in proj_data["classification"]["project_topic"]

    # 4. Test Analytics Summary (Python Pandas Computation)
    print("\n[4] Testing /api/analytics/summary (Pandas Aggregation)...")
    sum_res = client.get("/api/analytics/summary")
    assert sum_res.status_code == 200
    sum_data = sum_res.json()
    print(f"    Total Logged Queries : {sum_data['total_queries']}")
    print(f"    Recruiter %          : {sum_data['recruiter_percentage']}%")
    print(f"    Top Category         : {sum_data['top_category']}")
    print(f"    Top Project Topic    : {sum_data['top_project_topic']}")
    assert sum_data["total_queries"] > 0

    # 5. Test Excel Pivot Export
    print("\n[5] Testing /api/analytics/export-excel (Excel Pivot Generator)...")
    excel_res = client.get("/api/analytics/export-excel")
    assert excel_res.status_code == 200
    assert "openxmlformats-officedocument" in excel_res.headers.get("content-type", "")
    excel_bytes = io.BytesIO(excel_res.content)
    wb = openpyxl.load_workbook(excel_bytes)
    sheet_names = wb.sheetnames
    print("    Generated Excel Sheets:", sheet_names)
    assert "Executive_Summary" in sheet_names
    assert "Category_Pivot" in sheet_names
    assert "Project_Interest_Pivot" in sheet_names
    assert "Raw_Interaction_Logs" in sheet_names

    # 6. Test Frontend Static Asset Serving
    print("\n[6] Testing React SPA root serving...")
    spa_res = client.get("/")
    assert spa_res.status_code == 200
    assert "<!doctype html>" in spa_res.text.lower() or "<html" in spa_res.text.lower()
    print("    Frontend index.html served successfully!")

    print("\n" + "=" * 60)
    print("   ALL INTEGRATION TESTS PASSED PERFECTLY (100% SUCCESS)")
    print("=" * 60)

if __name__ == "__main__":
    test_full_system()
