import os
from datetime import datetime, timezone
import uuid
from typing import Optional, Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse, JSONResponse, FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

from backend.database import db, queries_collection, storage_mode
from backend.groq_service import generate_avid_response
from backend.analytics_engine import generate_analytics_summary, export_excel_pivot_report

app = FastAPI(
    title="AVID AI & Recruiter Query Analytics API",
    description="Backend API for Interactive Portfolio with Groq API, MongoDB event logging, and Python Pandas Analytics.",
    version="1.0.0"
)

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    recruiter_name: Optional[str] = None
    company: Optional[str] = None

class FeedbackRequest(BaseModel):
    query_id: str
    feedback: str  # "relevant", "irrelevant", etc.
    score: Optional[float] = None

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AVID AI Portfolio & Analytics API",
        "storage_mode": storage_mode,
        "total_events_logged": queries_collection.count_documents({})
    }

@app.post("/api/chat")
def chat_with_avid(payload: ChatRequest):
    if not payload.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
        
    session_id = payload.session_id or str(uuid.uuid4())
    
    # Generate AVID response via Groq API or contextual engine
    ai_result = generate_avid_response(payload.message, session_id)
    
    # Structured MongoDB Event Logging
    classification = ai_result["classification"]
    event_document = {
        "event_id": str(uuid.uuid4()),
        "session_id": session_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "query": payload.message,
        "response": ai_result["response"],
        "category": classification["category"],
        "project_topic": classification["project_topic"],
        "visitor_type": classification["visitor_type"],
        "is_recruiter": classification["is_recruiter"],
        "latency_ms": ai_result["latency_ms"],
        "relevance_score": ai_result["relevance_score"],
        "model_used": ai_result["model_used"],
        "metadata": {
            "recruiter_name": payload.recruiter_name,
            "company": payload.company
        }
    }
    
    insert_res = queries_collection.insert_one(event_document)
    
    return {
        "id": str(getattr(insert_res, "inserted_id", event_document["event_id"])),
        "session_id": session_id,
        "response": ai_result["response"],
        "classification": classification,
        "latency_ms": ai_result["latency_ms"],
        "relevance_score": ai_result["relevance_score"],
        "model_used": ai_result["model_used"]
    }

@app.get("/api/analytics/summary")
def get_analytics():
    """Returns real-time analytics processed via Python Pandas."""
    summary = generate_analytics_summary()
    return summary

@app.get("/api/analytics/export-excel")
def download_excel_report():
    """Generates and streams the Excel Pivot Table analysis report."""
    excel_stream = export_excel_pivot_report()
    filename = f"avid_recruiter_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    return StreamingResponse(
        excel_stream,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@app.post("/api/seed")
def seed_sample_data():
    """Seeds realistic sample recruiter and visitor query logs."""
    from scripts.seed_logs import populate_sample_logs
    count = populate_sample_logs()
    return {"message": f"Successfully seeded {count} sample recruiter and visitor interaction logs."}

@app.delete("/api/logs")
def clear_all_logs():
    """Clears all logged queries for a fresh demonstration."""
    queries_collection.delete_many({})
    return {"message": "All interaction logs cleared successfully."}

# Serve React build assets if present
frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/assets", StaticFiles(directory=os.path.join(frontend_dist, "assets")), name="static")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        if full_path.startswith("api"):
            raise HTTPException(status_code=404, detail="API route not found")
        file_path = os.path.join(frontend_dist, full_path)
        if os.path.isfile(file_path):
            return FileResponse(file_path)
        return FileResponse(os.path.join(frontend_dist, "index.html"))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app:app", host="127.0.0.1", port=8000, reload=True)
