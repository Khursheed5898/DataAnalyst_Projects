# Interactive Portfolio & Recruiter Query Analytics (AVID AI)

An AI conversational assistant (**AVID**) integrated with structured **MongoDB** event logging and a **Python (Pandas)** analytics engine to capture, categorize, and analyze real-time recruiter and visitor query patterns. Features automated **Microsoft Excel Pivot Table** reporting and an interactive **React.js** portfolio dashboard.

---

## 📌 Project Overview & Resume Claims Implementation

| Resume Bullet / Requirement | Implementation Details |
| :--- | :--- |
| **AVID AI Conversational Assistant** | Fast conversational agent powered by **Groq API** (`llama-3.3-70b-versatile` / `llama-3.1-8b-instant`) with automatic fallback to a contextual analytics engine. |
| **Structured MongoDB Event Logging** | Every interaction is timestamped and logged with schema: `event_id`, `session_id`, `query`, `response`, `category`, `project_topic`, `visitor_type`, `is_recruiter`, `latency_ms`, `relevance_score`, `metadata`. Supports live MongoDB or persistent fallback. |
| **Python & Pandas Analytics** | Aggregates logs, calculates query volume, category distributions, persona segmentation, top probed projects, response latency, and relevance scores. |
| **Excel Pivot Tables & Reporting** | Generates multi-tab formatted Excel workbooks (`.xlsx`) via OpenPyXL and Pandas with Pivot Tables (`Category_Pivot`, `Project_Interest_Pivot`, `Executive_Summary`, and `Raw_Interaction_Logs`). |
| **Full Stack & Tech Stack** | **Python (Pandas)**, **Microsoft Excel**, **MongoDB**, **REST APIs (FastAPI)**, **Groq API**, **React.js (Vite)**. |

---

## 🏗️ System Architecture & Data Pipeline

End-to-end architecture connecting the React.js Portfolio UI, FastAPI REST Backend, Groq LLM / Contextual Engine, MongoDB Event Logger, and Python Pandas Excel Pivot reporting:
![AVID AI System Architecture](visualizations/01_avid_system_architecture.png)

---

## 📊 Analytics Dashboard & Excel Pivot Report Previews

### Recruiter & Visitor Query Analytics Dashboard
Live metrics aggregated via Python (`Pandas`) from logged interaction events (query volume by category, high-interest project topics, visitor personas, and AI relevance benchmarks):
![Recruiter Query Analytics Dashboard](visualizations/02_recruiter_query_analytics_dashboard.png)

### Multi-Tab Excel Pivot Report (`reports/recruiter_analytics_report.xlsx`)
Automated OpenPyXL + Pandas workbook featuring `Executive_Summary`, `Category_Pivot`, `Project_Interest_Pivot`, and `Raw_Interaction_Logs`:
![Excel Pivot Report Preview](visualizations/03_excel_pivot_report_preview.png)

---

## 📁 Repository Structure

```
Recruiter-QA-Avid/
├── backend/
│   ├── __init__.py
│   ├── app.py                # FastAPI REST API & SPA static server
│   ├── database.py           # MongoDB connector with persistent fallback
│   ├── groq_service.py       # Groq API caller & intent categorization
│   └── analytics_engine.py   # Pandas aggregation & Excel Pivot Table generator
├── frontend/
│   ├── src/
│   │   ├── App.jsx           # React Portfolio & Recruiter Analytics UI
│   │   ├── index.css         # Modern glassmorphism UI styles
│   │   └── main.jsx
│   ├── dist/                 # Production-built React SPA assets
│   ├── package.json
│   └── vite.config.js
├── scripts/
│   ├── seed_logs.py          # Populates realistic recruiter/visitor logs
│   ├── run_analytics.py      # Standalone CLI Pandas analytics & Excel export
│   ├── generate_visuals.py   # Generates architecture, dashboard & Excel preview PNGs
│   └── test_system.py        # End-to-end integration test suite
├── visualizations/           # Exported high-res architecture & dashboard PNGs
├── reports/
│   └── recruiter_analytics_report.xlsx # Generated multi-sheet Excel report
├── data/
│   └── mongodb_events.json   # Persistent document storage fallback
├── .env.example              # Environment variables template
├── .gitignore
├── requirements.txt          # Python dependencies
├── run.bat                   # 1-Click launcher for Windows
└── README.md
```

---

## 🚀 Full Working Steps to Run the Project

### Clone Repository
```bash
git clone https://github.com/Khursheed5898/DataAnalyst_Projects.git
cd DataAnalyst_Projects/PROJECTS/Recruiter-QA-Avid
```

### Option A: 1-Click Launch (Recommended on Windows)

Double click `run.bat` in the project root folder.
This will:
1. Ensure dependencies are installed.
2. Auto-seed realistic logs if database is empty.
3. Launch the FastAPI server on `http://127.0.0.1:8000`.
4. Automatically open your browser to the Interactive Portfolio and Analytics Dashboard.

---

### Option B: Manual Command-Line Steps

#### 1. Setup Python Environment & Install Dependencies
```bash
# In the project root directory:
pip install -r requirements.txt
```

#### 2. Configure Environment Variables (Optional)
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
- If you have a Groq API key: add `GROQ_API_KEY=gsk_...`
- If you have MongoDB running locally or Atlas: set `MONGO_URI=mongodb://localhost:27017`
*(Note: If you leave them empty, the application automatically runs using its high-fidelity contextual engine and persistent storage fallback, requiring zero setup!)*

#### 3. Run Standalone Python Analytics & Generate Excel Pivot Tables
Run the analytical pipeline directly from your terminal:
```bash
python scripts/run_analytics.py
```
**Output:**
- Computes aggregate metrics with Pandas (Total queries, recruiter traffic share, top categories, latency).
- Displays formatted pivot tables in console.
- Generates `reports/recruiter_analytics_report.xlsx` containing:
  - `Executive_Summary`: Key metrics and strategic actions to optimize response relevance.
  - `Category_Pivot`: Pivot table aggregating counts, latency, and relevance.
  - `Project_Interest_Pivot`: Cross-tabulation of project topics vs visitor personas.
  - `Raw_Interaction_Logs`: Clean tabular MongoDB event logs with styling.

#### 4. Run the Full Stack Web Application
```bash
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000 --reload
```
Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

#### 5. (Optional) Run Frontend in Hot-Reload Dev Mode
If you wish to edit the React frontend source files with live hot-reloading:
```bash
cd frontend
npm install
npm run dev
```
Open **[http://localhost:5173](http://localhost:5173)** in your browser (all `/api` calls are automatically proxied to FastAPI on port 8000).

---

## 🧪 Running Integration Tests

To verify all components (FastAPI endpoints, MongoDB event insertion, Groq categorization, Pandas analytics, and Excel generation):
```bash
python scripts/test_system.py
```
Expected output:
```
ALL INTEGRATION TESTS PASSED PERFECTLY (100% SUCCESS)
```
