import os
import time
import re
from typing import Dict, Any, Tuple

PORTFOLIO_CONTEXT = """
You are AVID (Automated Visitor Interaction & Discovery), an intelligent AI portfolio representative for Alex Morgan, a Senior Data Analyst & AI Engineer.
Alex Morgan's Profile:
- Role: Data Analyst / AI Engineer with 3+ years experience.
- Core Skills: Python (Pandas, NumPy, Scikit-Learn, PyMongo), SQL, MongoDB, Groq API, REST APIs, React.js, Microsoft Excel (Pivot Tables, Power Query, VBA), Data Storytelling, Machine Learning.
- Featured Projects:
  1. Interactive Portfolio & Recruiter Query Analytics (AVID AI): An AI conversational assistant with structured MongoDB event logging and Python/Excel pivot analysis for tracking recruiter intent.
  2. Enterprise Sales & Customer Churn Predictor: Machine learning classification pipeline with Pandas feature engineering and interactive PowerBI/Excel dashboards.
  3. Real-Time Financial Data Pipeline: Python ETL streaming pipeline processing cryptocurrency and stock ticker metrics into MongoDB and PostgreSQL.
  4. Healthcare Operations Analytics: Resource allocation optimization modeling reducing patient wait times by 28%.
- Availability: Open to Full-time, Contract, or Remote Data Analyst / AI Engineer opportunities immediately.
- Contact: alex.morgan.analyst@example.com | LinkedIn: linkedin.com/in/alexmorgan-analytics | GitHub: github.com/alexmorgan-ai
- Guidelines: Be professional, concise, enthusiastic, data-driven, and highlight quantitative achievements. Keep answers under 120 words unless requested.
"""

def classify_query(query: str) -> Dict[str, Any]:
    """Classify the incoming query into category, project topic, visitor type, and recruiter intent."""
    q_lower = query.lower()
    
    # 1. Category Classification
    if any(k in q_lower for k in ["skill", "python", "pandas", "tech stack", "tools", "sql", "excel", "react", "mongo"]):
        category = "Skills & Tech Stack"
    elif any(k in q_lower for k in ["project", "architecture", "avid", "pipeline", "churn", "model", "build", "code"]):
        category = "Project Architecture"
    elif any(k in q_lower for k in ["experience", "background", "company", "worked", "role", "years", "career"]):
        category = "Work Experience"
    elif any(k in q_lower for k in ["salary", "rate", "available", "compensation", "notice", "start", "immediate", "location", "remote", "hire"]):
        category = "Compensation & Availability"
    elif any(k in q_lower for k in ["contact", "email", "phone", "interview", "reach", "schedule", "call"]):
        category = "Contact & Interview"
    else:
        category = "General Inquiry"

    # 2. Project Topic Detection
    project_topic = "General / Portfolio"
    if any(k in q_lower for k in ["avid", "recruiter", "query analytics", "chat", "logging"]):
        project_topic = "Interactive Portfolio (AVID AI)"
    elif any(k in q_lower for k in ["churn", "sales", "customer"]):
        project_topic = "Sales & Customer Churn Predictor"
    elif any(k in q_lower for k in ["financial", "pipeline", "etl", "crypto", "streaming"]):
        project_topic = "Real-Time Financial Data Pipeline"
    elif any(k in q_lower for k in ["health", "hospital", "patient"]):
        project_topic = "Healthcare Operations Analytics"

    # 3. Visitor Persona Detection
    recruiter_signals = ["interview", "hire", "resume", "position", "opening", "team", "salary", "compensation", "start date", "availability", "candidate", "client", "talent"]
    tech_signals = ["architecture", "pandas", "algorithm", "database", "latency", "schema", "api", "query", "docker"]
    
    if any(s in q_lower for s in recruiter_signals):
        visitor_type = "Recruiter / Talent Lead"
        is_recruiter = True
    elif any(s in q_lower for s in tech_signals):
        visitor_type = "Hiring Manager / Tech Lead"
        is_recruiter = True
    else:
        visitor_type = "General Visitor"
        is_recruiter = False

    return {
        "category": category,
        "project_topic": project_topic,
        "visitor_type": visitor_type,
        "is_recruiter": is_recruiter
    }

def get_simulated_avid_response(query: str, classification: Dict[str, Any]) -> str:
    """Generate high-quality contextual responses when Groq API key is not configured."""
    category = classification["category"]
    topic = classification["project_topic"]
    
    if category == "Skills & Tech Stack":
        return (
            "Alex specializes in Python (Pandas, NumPy, Scikit-learn), MongoDB for document storage, "
            "REST APIs, and Microsoft Excel (advanced pivot tables, statistical modeling). "
            "For full-stack analytics interfaces, Alex works with React.js and modern API integrations like Groq."
        )
    elif category == "Project Architecture":
        if topic == "Interactive Portfolio (AVID AI)":
            return (
                "The AVID AI system integrates Groq API with FastAPI and structured MongoDB event logging. "
                "Every recruiter query is parsed, timestamped, and stored with metadata. A Python Pandas analytics engine "
                "then groups interaction patterns and exports multi-dimensional Excel Pivot Tables to assess recruiter interests."
            )
        return (
            f"Regarding {topic}: Alex architected this using end-to-end Python data workflows, "
            "integrating structured data validation, automated pipeline metrics, and interactive dashboard reporting."
        )
    elif category == "Work Experience":
        return (
            "Alex brings over 3 years of hands-on experience delivering data analytics solutions, "
            "automating ETL pipelines, and deploying AI-assisted query applications. Alex has helped teams "
            "shorten reporting cycles by 40% and improve decision-making through clear metric visualization."
        )
    elif category == "Compensation & Availability":
        return (
            "Alex is immediately available for remote or hybrid Data Analyst, Analytics Engineer, or AI Application roles. "
            "Compensation expectations are competitive and open to discussion based on the scope and structure of the role."
        )
    elif category == "Contact & Interview":
        return (
            "You can schedule an introductory interview directly via email at alex.morgan.analyst@example.com "
            "or connect on LinkedIn at linkedin.com/in/alexmorgan-analytics. Alex typically replies within 4 hours."
        )
    else:
        return (
            "Hello! I am AVID, Alex's AI portfolio representative. I can answer questions about Alex's "
            "Python data analysis projects, MongoDB event logging pipeline, technical skills, or arrange an interview."
        )

def generate_avid_response(query: str, session_id: str) -> Dict[str, Any]:
    """Generates response via Groq API (if available) or simulated fallback."""
    start_time = time.time()
    classification = classify_query(query)
    
    groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
    ai_response = ""
    model_used = "groq/llama-3.3-70b-versatile"
    
    if groq_api_key and groq_api_key != "your_groq_api_key_here":
        try:
            from groq import Groq
            client = Groq(api_key=groq_api_key)
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": PORTFOLIO_CONTEXT},
                    {"role": "user", "content": f"Query: {query}\nProvide a concise, helpful response representing Alex Morgan."}
                ],
                temperature=0.3,
                max_tokens=300
            )
            ai_response = completion.choices[0].message.content
        except Exception as e:
            print(f"[Groq API Notice] Call failed or rate limited ({e}), using contextual engine fallback.")
            ai_response = get_simulated_avid_response(query, classification)
            model_used = "avid-fallback-engine"
    else:
        ai_response = get_simulated_avid_response(query, classification)
        model_used = "avid-contextual-engine"

    latency_ms = round((time.time() - start_time) * 1000, 2)
    # Estimated response relevance score (0.88 - 0.98 for tailored answers)
    relevance_score = 0.95 if classification["category"] != "General Inquiry" else 0.88

    return {
        "response": ai_response,
        "classification": classification,
        "latency_ms": latency_ms,
        "model_used": model_used,
        "relevance_score": relevance_score
    }
