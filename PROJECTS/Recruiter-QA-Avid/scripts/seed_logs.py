import os
import sys
import random
import uuid
from datetime import datetime, timedelta, timezone

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.database import queries_collection
from backend.groq_service import classify_query, get_simulated_avid_response

SAMPLE_QUERIES = [
    # Skills & Tech Stack
    ("Does Alex have hands-on experience with Python, Pandas, and MongoDB?", "Skills & Tech Stack", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("What libraries in Python does Alex use for data wrangling and analytics?", "Skills & Tech Stack", "General / Portfolio", "Hiring Manager / Tech Lead", True),
    ("How proficient is Alex with Microsoft Excel, Pivot Tables, and statistical formulas?", "Skills & Tech Stack", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Has Alex used React.js alongside Python REST APIs?", "Skills & Tech Stack", "Interactive Portfolio (AVID AI)", "Hiring Manager / Tech Lead", True),
    ("What SQL dialects and NoSQL databases has Alex worked with?", "Skills & Tech Stack", "Real-Time Financial Data Pipeline", "Hiring Manager / Tech Lead", True),
    
    # Project Architecture
    ("What is the architecture behind the AVID AI Recruiter Analytics project?", "Project Architecture", "Interactive Portfolio (AVID AI)", "Hiring Manager / Tech Lead", True),
    ("Can Alex walk me through the Sales & Customer Churn Prediction project?", "Project Architecture", "Sales & Customer Churn Predictor", "Recruiter / Talent Lead", True),
    ("How does the real-time financial data pipeline handle streaming ticker data?", "Project Architecture", "Real-Time Financial Data Pipeline", "Hiring Manager / Tech Lead", True),
    ("Explain the MongoDB schema used to log recruiter query events.", "Project Architecture", "Interactive Portfolio (AVID AI)", "Hiring Manager / Tech Lead", True),
    ("What metrics were optimized in the Healthcare Operations Analytics project?", "Project Architecture", "Healthcare Operations Analytics", "Recruiter / Talent Lead", True),
    ("How does AVID AI categorize incoming recruiter questions?", "Project Architecture", "Interactive Portfolio (AVID AI)", "Hiring Manager / Tech Lead", True),
    ("What machine learning algorithms were compared for the churn predictor?", "Project Architecture", "Sales & Customer Churn Predictor", "Hiring Manager / Tech Lead", True),

    # Work Experience
    ("How many years of professional experience does Alex have as a Data Analyst?", "Work Experience", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Can you summarize Alex's key achievements in previous analytics roles?", "Work Experience", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Has Alex worked in cross-functional Agile teams with product managers?", "Work Experience", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("What kind of business stakeholders has Alex presented insights to?", "Work Experience", "General / Portfolio", "Recruiter / Talent Lead", True),

    # Compensation & Availability
    ("Is Alex available for immediate hire or what is the notice period?", "Compensation & Availability", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Is Alex open to remote, hybrid, or on-site Data Analyst positions?", "Compensation & Availability", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("What is the target base salary or contract hourly rate for Alex?", "Compensation & Availability", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Would Alex consider a full-time Senior Analytics Engineer position?", "Compensation & Availability", "General / Portfolio", "Recruiter / Talent Lead", True),

    # Contact & Interview
    ("How can I schedule a 15-minute phone screening with Alex?", "Contact & Interview", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("What is Alex's direct email and LinkedIn profile?", "Contact & Interview", "General / Portfolio", "Recruiter / Talent Lead", True),
    ("Can we book an interview slot for Thursday afternoon?", "Contact & Interview", "General / Portfolio", "Recruiter / Talent Lead", True),

    # General / Casual Visitors
    ("Hi there! What cool projects can I see on this portfolio?", "General Inquiry", "Interactive Portfolio (AVID AI)", "General Visitor", False),
    ("Who created this portfolio website?", "General Inquiry", "General / Portfolio", "General Visitor", False),
    ("Tell me a fun fact about this AI assistant.", "General Inquiry", "Interactive Portfolio (AVID AI)", "General Visitor", False),
    ("What visual tools did you use to design this website?", "General Inquiry", "General / Portfolio", "General Visitor", False),
]

RECRUITER_COMPANIES = [
    ("Sarah Jenkins", "Apex Talent Partners"),
    ("David Chen", "Fintech Innovations Corp"),
    ("Elena Rostova", "CloudScale AI Labs"),
    ("Marcus Brody", "HealthMetrics Global"),
    ("Jessica Vance", "Vanguard Analytics"),
    (None, None)
]

def populate_sample_logs(num_records: int = 45) -> int:
    """Populates realistic interaction logs across the past 7 days."""
    now = datetime.now(timezone.utc)
    seeded_docs = []
    
    # Session pooling
    sessions = [str(uuid.uuid4()) for _ in range(12)]

    for i in range(num_records):
        query_text, cat, topic, visitor_type, is_recruiter = random.choice(SAMPLE_QUERIES)
        session_id = random.choice(sessions)
        recruiter_name, company = random.choice(RECRUITER_COMPANIES)
        
        # Spread timestamps over the last 5 days
        minutes_ago = random.randint(10, 5 * 24 * 60)
        timestamp = (now - timedelta(minutes=minutes_ago)).isoformat()
        
        classification = {
            "category": cat,
            "project_topic": topic,
            "visitor_type": visitor_type,
            "is_recruiter": is_recruiter
        }
        
        simulated_response = get_simulated_avid_response(query_text, classification)
        latency = round(random.uniform(90.0, 320.0), 1)
        relevance = round(random.uniform(0.91, 0.99), 2) if is_recruiter else round(random.uniform(0.85, 0.94), 2)
        
        doc = {
            "event_id": str(uuid.uuid4()),
            "session_id": session_id,
            "timestamp": timestamp,
            "query": query_text,
            "response": simulated_response,
            "category": cat,
            "project_topic": topic,
            "visitor_type": visitor_type,
            "is_recruiter": is_recruiter,
            "latency_ms": latency,
            "relevance_score": relevance,
            "model_used": "groq/llama-3.3-70b-versatile" if random.random() > 0.3 else "avid-contextual-engine",
            "metadata": {
                "recruiter_name": recruiter_name if is_recruiter else None,
                "company": company if is_recruiter else None
            }
        }
        seeded_docs.append(doc)

    queries_collection.insert_many(seeded_docs)
    print(f"Successfully seeded {len(seeded_docs)} recruiter and visitor interaction events into MongoDB/Store.")
    return len(seeded_docs)

if __name__ == "__main__":
    count = populate_sample_logs(50)
    print("Done! You can now run analytics with `python scripts/run_analytics.py`.")
