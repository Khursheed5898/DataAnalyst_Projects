import React, { useState, useEffect, useRef } from 'react';
import { 
  Bot, 
  Send, 
  X, 
  BarChart3, 
  Briefcase, 
  Download, 
  Database, 
  Sparkles, 
  Cpu, 
  CheckCircle2, 
  ExternalLink, 
  TrendingUp, 
  UserCheck, 
  RefreshCw,
  Search,
  MessageSquare,
  Layers
} from 'lucide-react';

const SUGGESTIONS = [
  "Does Alex have experience with Python, Pandas, and MongoDB?",
  "What is the architecture behind AVID AI and MongoDB logging?",
  "Can you summarize Alex's high-impact data analytics projects?",
  "Is Alex available for immediate hire or contract roles?",
  "How are Excel Pivot Tables integrated with Python?"
];

export default function App() {
  const [activeTab, setActiveTab] = useState('portfolio'); // 'portfolio' | 'analytics'
  const [isChatOpen, setIsChatOpen] = useState(false);
  const [chatMessages, setChatMessages] = useState([
    {
      sender: 'avid',
      text: "Hello! I'm AVID, Alex Morgan's AI portfolio representative. I can answer questions about Alex's technical skills, Python & MongoDB projects, availability, or architectural details. What would you like to know?",
      meta: { category: "Greeting", relevance: 100 }
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId] = useState(() => 'sess_' + Math.random().toString(36).substring(2, 9));
  const [isRecruiterMode, setIsRecruiterMode] = useState(false);
  const [recruiterName, setRecruiterName] = useState('');
  const [recruiterCompany, setRecruiterCompany] = useState('');

  // Analytics state
  const [analytics, setAnalytics] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [healthStatus, setHealthStatus] = useState({ storage_mode: 'Loading...', total_events_logged: 0 });

  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    if (isChatOpen) {
      scrollToBottom();
    }
  }, [chatMessages, isChatOpen]);

  // Fetch health and analytics summary
  const fetchAnalytics = async () => {
    try {
      const [sumRes, healthRes] = await Promise.all([
        fetch('/api/analytics/summary'),
        fetch('/api/health')
      ]);
      if (sumRes.ok) {
        const sumData = await sumRes.json();
        setAnalytics(sumData);
      }
      if (healthRes.ok) {
        const healthData = await healthRes.json();
        setHealthStatus(healthData);
      }
    } catch (err) {
      console.error("Failed to load analytics:", err);
    }
  };

  useEffect(() => {
    fetchAnalytics();
    const interval = setInterval(fetchAnalytics, 15000);
    return () => clearInterval(interval);
  }, []);

  // Handle chat submission
  const handleSendMessage = async (queryText) => {
    const textToSend = queryText || inputMessage;
    if (!textToSend.trim() || isLoading) return;

    const userMsg = { sender: 'user', text: textToSend };
    setChatMessages(prev => [...prev, userMsg]);
    setInputMessage('');
    setIsLoading(true);

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: textToSend,
          session_id: sessionId,
          recruiter_name: isRecruiterMode ? recruiterName : null,
          company: isRecruiterMode ? recruiterCompany : null
        })
      });

      if (!res.ok) throw new Error("Server error");
      const data = await res.json();

      const botMsg = {
        sender: 'avid',
        text: data.response,
        meta: {
          category: data.classification?.category,
          project_topic: data.classification?.project_topic,
          latency: data.latency_ms,
          relevance: Math.round(data.relevance_score * 100),
          isRecruiter: data.classification?.is_recruiter
        }
      };
      setChatMessages(prev => [...prev, botMsg]);
      // Refresh analytics in background to reflect newly logged MongoDB event
      fetchAnalytics();
    } catch (err) {
      setChatMessages(prev => [
        ...prev,
        { sender: 'avid', text: "Connection error communicating with AVID AI. Please ensure the backend is running." }
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  // Trigger AVID from project card
  const handleAskProject = (projectName) => {
    setIsChatOpen(true);
    handleSendMessage(`Tell me in detail about the architecture and key analytics of the "${projectName}" project.`);
  };

  // Seed sample data
  const handleSeedData = async () => {
    try {
      await fetch('/api/seed', { method: 'POST' });
      await fetchAnalytics();
      alert("Successfully seeded 50 realistic recruiter interaction logs!");
    } catch (err) {
      alert("Error seeding logs: " + err.message);
    }
  };

  // Filtered queries in analytics table
  const filteredQueries = (analytics?.recent_queries || []).filter(q => 
    q.query.toLowerCase().includes(searchTerm.toLowerCase()) ||
    q.category.toLowerCase().includes(searchTerm.toLowerCase()) ||
    q.project_topic.toLowerCase().includes(searchTerm.toLowerCase()) ||
    q.visitor_type.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="app-container">
      {/* Top Navbar */}
      <header className="navbar">
        <div className="brand">
          <div className="brand-icon">
            <Cpu size={20} />
          </div>
          <div className="brand-text">
            <h1>AVID AI</h1>
            <span>Portfolio & Recruiter Query Analytics</span>
          </div>
        </div>

        <nav className="nav-tabs">
          <button 
            className={`tab-btn ${activeTab === 'portfolio' ? 'active' : ''}`}
            onClick={() => setActiveTab('portfolio')}
          >
            <Briefcase size={16} />
            <span>Interactive Portfolio</span>
          </button>
          <button 
            className={`tab-btn ${activeTab === 'analytics' ? 'active' : ''}`}
            onClick={() => setActiveTab('analytics')}
          >
            <BarChart3 size={16} />
            <span>Recruiter Analytics</span>
          </button>
        </nav>

        <div className="nav-actions">
          <div className="status-pill" title={`Storage mode: ${healthStatus.storage_mode}`}>
            <span className="pulse-dot"></span>
            <span>MongoDB: {healthStatus.storage_mode === 'mongodb' ? 'Connected' : 'Active (Local Sync)'}</span>
          </div>

          <a 
            href="/api/analytics/export-excel" 
            className="btn-secondary"
            title="Download Excel Pivot Table Report"
          >
            <Download size={14} />
            <span>Excel Pivot Export</span>
          </a>

          <button 
            onClick={handleSeedData} 
            className="btn-secondary"
            title="Seed 50 sample recruiter interaction logs"
          >
            <RefreshCw size={14} />
            <span>Seed Logs</span>
          </button>
        </div>
      </header>

      {/* Main Content Area */}
      <main className="main-content">
        {activeTab === 'portfolio' ? (
          /* ================= PORTFOLIO VIEW ================= */
          <div>
            {/* Hero Section */}
            <section className="hero-section">
              <div className="hero-badge">
                <Sparkles size={14} />
                <span>AI Conversational Portfolio Representative</span>
              </div>
              <h2 className="hero-title">Alex Morgan</h2>
              <p className="hero-subtitle">
                Senior Data Analyst & AI Engineer specializing in end-to-end Python data workflows, 
                high-performance MongoDB analytics, Groq API conversational assistants, and executive 
                Microsoft Excel Pivot Table intelligence.
              </p>

              <div className="tags-row">
                <span className="tag-pill highlight">🟢 Available Immediately</span>
                <span className="tag-pill">Python (Pandas, NumPy)</span>
                <span className="tag-pill">MongoDB & NoSQL</span>
                <span className="tag-pill">Groq API (Llama 3.3)</span>
                <span className="tag-pill">Microsoft Excel Pivot Tables</span>
                <span className="tag-pill">React.js & REST APIs</span>
                <span className="tag-pill">SQL & Data Modeling</span>
              </div>
            </section>

            {/* Featured Projects Grid */}
            <div className="section-header">
              <h3 className="section-title">Featured Projects</h3>
              <span style={{ fontSize: '0.85rem', color: '#9ca3af' }}>Click "Ask AVID" on any project to converse directly</span>
            </div>

            <div className="projects-grid">
              {/* Project 1 */}
              <div className="project-card">
                <div className="project-header">
                  <span className="project-category">AI & Analytics</span>
                  <div className="badge-cat">Featured</div>
                </div>
                <h4 className="project-title">Interactive Portfolio & Recruiter Query Analytics (AVID AI)</h4>
                <p className="project-desc">
                  Integrated an AI conversational assistant (AVID) with structured MongoDB event logging to capture 
                  real-time visitor and recruiter query patterns. Analyzed interaction logs and question categories 
                  using Python and Excel Pivot Tables to identify high-interest project topics and improve response relevance.
                </p>
                <div className="tech-stack-row">
                  <span className="tech-badge">Python (Pandas)</span>
                  <span className="tech-badge">MongoDB</span>
                  <span className="tech-badge">Excel Pivot Tables</span>
                  <span className="tech-badge">Groq API</span>
                  <span className="tech-badge">React.js</span>
                  <span className="tech-badge">FastAPI</span>
                </div>
                <div className="project-footer">
                  <button className="ask-avid-btn" onClick={() => handleAskProject("AVID AI Recruiter Analytics")}>
                    <Bot size={14} />
                    <span>Ask AVID About This</span>
                  </button>
                  <button className="btn-secondary" style={{ padding: '4px 10px', fontSize: '0.75rem' }} onClick={() => setActiveTab('analytics')}>
                    <span>View Analytics</span>
                  </button>
                </div>
              </div>

              {/* Project 2 */}
              <div className="project-card">
                <div className="project-header">
                  <span className="project-category">Machine Learning</span>
                  <div className="badge-cat" style={{ background: 'rgba(139, 92, 246, 0.15)', color: '#c084fc' }}>Production</div>
                </div>
                <h4 className="project-title">Sales & Customer Churn Prediction Engine</h4>
                <p className="project-desc">
                  End-to-end churn classification model utilizing Random Forest and XGBoost. Features automated 
                  data preprocessing with Pandas, feature importance evaluation, and an interactive executive Excel 
                  Pivot Table dashboard identifying at-risk accounts with 89.4% precision.
                </p>
                <div className="tech-stack-row">
                  <span className="tech-badge">Python</span>
                  <span className="tech-badge">Pandas</span>
                  <span className="tech-badge">Scikit-Learn</span>
                  <span className="tech-badge">Excel Dashboards</span>
                  <span className="tech-badge">FastAPI</span>
                </div>
                <div className="project-footer">
                  <button className="ask-avid-btn" onClick={() => handleAskProject("Sales & Customer Churn Predictor")}>
                    <Bot size={14} />
                    <span>Ask AVID About This</span>
                  </button>
                </div>
              </div>

              {/* Project 3 */}
              <div className="project-card">
                <div className="project-header">
                  <span className="project-category">Data Engineering</span>
                  <div className="badge-cat" style={{ background: 'rgba(6, 182, 212, 0.15)', color: '#67e8f9' }}>Streaming</div>
                </div>
                <h4 className="project-title">Real-Time Financial Data Ingestion Pipeline</h4>
                <p className="project-desc">
                  High-throughput streaming ETL pipeline ingesting live financial market tickers, validating data integrity, 
                  and writing partitioned time-series collections into MongoDB. Reduced query latency by 45% using indexed 
                  aggregation pipelines.
                </p>
                <div className="tech-stack-row">
                  <span className="tech-badge">Python</span>
                  <span className="tech-badge">MongoDB</span>
                  <span className="tech-badge">REST APIs</span>
                  <span className="tech-badge">PostgreSQL</span>
                  <span className="tech-badge">Docker</span>
                </div>
                <div className="project-footer">
                  <button className="ask-avid-btn" onClick={() => handleAskProject("Real-Time Financial Data Pipeline")}>
                    <Bot size={14} />
                    <span>Ask AVID About This</span>
                  </button>
                </div>
              </div>

              {/* Project 4 */}
              <div className="project-card">
                <div className="project-header">
                  <span className="project-category">Operations Analytics</span>
                  <div className="badge-cat" style={{ background: 'rgba(16, 185, 129, 0.15)', color: '#6ee7b7' }}>Impact</div>
                </div>
                <h4 className="project-title">Healthcare Resource Optimization & Wait Time Reduction</h4>
                <p className="project-desc">
                  Statistical simulation and queue modeling for hospital resource allocation. Analyzed 140,000+ patient 
                  records with Pandas and developed prescriptive Excel scheduling templates, reducing emergency room 
                  wait times by 28%.
                </p>
                <div className="tech-stack-row">
                  <span className="tech-badge">Python (Pandas)</span>
                  <span className="tech-badge">SciPy</span>
                  <span className="tech-badge">Excel Modeling</span>
                  <span className="tech-badge">Seaborn</span>
                </div>
                <div className="project-footer">
                  <button className="ask-avid-btn" onClick={() => handleAskProject("Healthcare Operations Optimization")}>
                    <Bot size={14} />
                    <span>Ask AVID About This</span>
                  </button>
                </div>
              </div>
            </div>

            {/* Technical Skills Matrix */}
            <div className="section-header">
              <h3 className="section-title">Technical Skills Matrix</h3>
            </div>
            <div className="skills-grid">
              <div className="skill-category-card">
                <h3>📊 Data Analytics & Wrangling</h3>
                <div className="skill-items">
                  <span className="skill-item">Python (Pandas, NumPy)</span>
                  <span className="skill-item">Microsoft Excel (Pivot Tables)</span>
                  <span className="skill-item">Power Query & Data Modeling</span>
                  <span className="skill-item">Exploratory Data Analysis (EDA)</span>
                  <span className="skill-item">Statistical Analysis</span>
                </div>
              </div>

              <div className="skill-category-card">
                <h3>🗄️ Database & Event Logging</h3>
                <div className="skill-items">
                  <span className="skill-item">MongoDB (Aggregation Pipelines)</span>
                  <span className="skill-item">PyMongo</span>
                  <span className="skill-item">PostgreSQL / SQL</span>
                  <span className="skill-item">Structured Event Tracking</span>
                  <span className="skill-item">JSON Document Schemas</span>
                </div>
              </div>

              <div className="skill-category-card">
                <h3>⚡ AI, APIs & Full Stack</h3>
                <div className="skill-items">
                  <span className="skill-item">Groq API (Llama 3.3 / 3.1)</span>
                  <span className="skill-item">FastAPI REST Services</span>
                  <span className="skill-item">React.js Web Applications</span>
                  <span className="skill-item">Prompt Engineering</span>
                  <span className="skill-item">Intent Classification</span>
                </div>
              </div>
            </div>
          </div>
        ) : (
          /* ================= RECRUITER ANALYTICS DASHBOARD ================= */
          <div>
            {/* KPI Cards */}
            <div className="kpi-grid">
              <div className="kpi-card">
                <span className="kpi-label">Total Queries</span>
                <span className="kpi-value">{analytics?.total_queries || 0}</span>
                <span className="kpi-sub">MongoDB interaction events</span>
              </div>
              <div className="kpi-card">
                <span className="kpi-label">Recruiter Share</span>
                <span className="kpi-value" style={{ color: '#34d399' }}>{analytics?.recruiter_percentage || 0}%</span>
                <span className="kpi-sub">Talent & tech leads</span>
              </div>
              <div className="kpi-card">
                <span className="kpi-label">Top Category</span>
                <span className="kpi-value" style={{ fontSize: '1.25rem', color: '#93c5fd' }}>{analytics?.top_category || 'N/A'}</span>
                <span className="kpi-sub">Most probed area</span>
              </div>
              <div className="kpi-card">
                <span className="kpi-label">High-Interest Topic</span>
                <span className="kpi-value" style={{ fontSize: '1.15rem', color: '#c084fc' }}>{analytics?.top_project_topic || 'N/A'}</span>
                <span className="kpi-sub">Leading project query</span>
              </div>
              <div className="kpi-card">
                <span className="kpi-label">Avg Relevance</span>
                <span className="kpi-value" style={{ color: '#fbbf24' }}>{analytics?.avg_relevance_score || 0}%</span>
                <span className="kpi-sub">Confidence score</span>
              </div>
              <div className="kpi-card">
                <span className="kpi-label">Avg Latency</span>
                <span className="kpi-value">{analytics?.avg_latency_ms || 0} ms</span>
                <span className="kpi-sub">Groq / engine speed</span>
              </div>
            </div>

            {/* Excel Download Banner */}
            <div className="excel-banner">
              <div className="excel-banner-text">
                <h3>📊 Excel Pivot Tables & Recruiter Analytics Report</h3>
                <p>
                  Built with Python Pandas & OpenPyXL: Includes Category Pivots, Project Topic Cross-tabulation, 
                  Executive Recommendations, and Raw Interaction Logs with formatted styling.
                </p>
              </div>
              <a href="/api/analytics/export-excel" className="btn-primary" style={{ padding: '10px 20px', fontSize: '0.9rem' }}>
                <Download size={16} />
                <span>Download .xlsx Report</span>
              </a>
            </div>

            {/* Charts Grid */}
            <div className="charts-grid">
              {/* Category Distribution */}
              <div className="chart-card">
                <div className="chart-header">
                  <h3>Question Categories Distribution</h3>
                  <span className="badge-cat">Python Pandas Analysis</span>
                </div>
                <div>
                  {(analytics?.category_distribution || []).map((item, idx) => (
                    <div className="bar-item" key={idx}>
                      <div className="bar-info">
                        <span style={{ fontWeight: 600 }}>{item.category}</span>
                        <span style={{ color: '#9ca3af' }}>{item.count} queries ({item.percentage}%)</span>
                      </div>
                      <div className="bar-track">
                        <div className="bar-fill" style={{ width: `${Math.min(item.percentage, 100)}%` }}></div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Project Topic Ranking */}
              <div className="chart-card">
                <div className="chart-header">
                  <h3>High-Interest Project Topics</h3>
                  <span className="badge-cat" style={{ background: 'rgba(139, 92, 246, 0.15)', color: '#c084fc' }}>Recruiter Interest</span>
                </div>
                <div>
                  {(analytics?.project_topic_ranking || []).map((item, idx) => (
                    <div className="bar-item" key={idx}>
                      <div className="bar-info">
                        <span style={{ fontWeight: 600 }}>{item.topic}</span>
                        <span style={{ color: '#9ca3af' }}>{item.count} mentions ({item.percentage}%)</span>
                      </div>
                      <div className="bar-track">
                        <div className="bar-fill purple" style={{ width: `${Math.min(item.percentage * 1.5, 100)}%` }}></div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Live MongoDB Query Logs Table */}
            <section className="logs-section">
              <div className="logs-controls">
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <Database size={18} style={{ color: '#60a5fa' }} />
                  <h3 style={{ fontSize: '1.1rem', fontWeight: 700 }}>Structured MongoDB Interaction Stream</h3>
                </div>
                <div style={{ position: 'relative' }}>
                  <input 
                    type="text" 
                    placeholder="Filter by question, topic, or persona..." 
                    className="search-input"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                  />
                </div>
              </div>

              <div className="logs-table-wrapper">
                <table className="logs-table">
                  <thead>
                    <tr>
                      <th>Time</th>
                      <th>Visitor Persona</th>
                      <th>Category</th>
                      <th>High-Interest Project</th>
                      <th>Visitor Query</th>
                      <th>AVID AI Response</th>
                      <th>Latency</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredQueries.length > 0 ? (
                      filteredQueries.map((log, idx) => (
                        <tr key={idx}>
                          <td style={{ whiteSpace: 'nowrap', color: '#9ca3af', fontFamily: 'var(--font-mono)' }}>
                            {log.timestamp.slice(11, 19)}
                          </td>
                          <td>
                            {log.is_recruiter ? (
                              <span className="badge-recruiter">Recruiter</span>
                            ) : (
                              <span style={{ color: '#9ca3af', fontSize: '0.75rem' }}>Visitor</span>
                            )}
                          </td>
                          <td>
                            <span className="badge-cat">{log.category}</span>
                          </td>
                          <td style={{ color: '#c084fc', fontWeight: 500 }}>
                            {log.project_topic}
                          </td>
                          <td style={{ maxWidth: '240px', fontWeight: 500 }}>
                            {log.query}
                          </td>
                          <td style={{ maxWidth: '300px', color: '#9ca3af', fontSize: '0.78rem' }}>
                            {log.response.length > 90 ? log.response.slice(0, 90) + '...' : log.response}
                          </td>
                          <td style={{ fontFamily: 'var(--font-mono)', fontSize: '0.75rem', color: '#60a5fa' }}>
                            {log.latency_ms}ms
                          </td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan={7} style={{ textAlign: 'center', padding: '2rem', color: '#9ca3af' }}>
                          No queries match your search filter. Click "Seed Logs" or chat with AVID to record new events!
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </section>
          </div>
        )}
      </main>

      {/* Floating AVID AI Chat Trigger Button */}
      {!isChatOpen && (
        <button className="avid-trigger-btn" onClick={() => setIsChatOpen(true)}>
          <Bot size={20} />
          <span>Chat with AVID AI</span>
        </button>
      )}

      {/* Slide-up AVID AI Chat Drawer */}
      {isChatOpen && (
        <div className="avid-chat-drawer">
          <div className="chat-header">
            <div className="chat-header-left">
              <div className="chat-avatar">
                <Bot size={18} />
              </div>
              <div className="chat-title">
                <h4>AVID AI Assistant</h4>
                <span><span className="pulse-dot"></span> Live & Logging to MongoDB</span>
              </div>
            </div>
            <button className="chat-close-btn" onClick={() => setIsChatOpen(false)}>
              <X size={18} />
            </button>
          </div>

          {/* Recruiter persona banner */}
          <div className="recruiter-tag-bar">
            <label style={{ display: 'flex', alignItems: 'center', gap: '6px', cursor: 'pointer' }}>
              <input 
                type="checkbox" 
                checked={isRecruiterMode} 
                onChange={(e) => setIsRecruiterMode(e.target.checked)} 
              />
              <span>I am a Recruiter / Hiring Lead</span>
            </label>
            {isRecruiterMode && (
              <span style={{ fontSize: '0.68rem', color: '#34d399' }}>Enhanced intent logging</span>
            )}
          </div>

          {/* Message Thread */}
          <div className="chat-messages">
            {chatMessages.map((msg, index) => (
              <div key={index} className={`message-bubble ${msg.sender}`}>
                <p>{msg.text}</p>
                {msg.meta && (
                  <div className="msg-meta">
                    {msg.meta.category && <span className="badge-cat">{msg.meta.category}</span>}
                    {msg.meta.relevance && <span>{msg.meta.relevance}% relevant</span>}
                    {msg.meta.latency && <span>{msg.meta.latency}ms</span>}
                  </div>
                )}
              </div>
            ))}
            {isLoading && (
              <div className="message-bubble avid">
                <p style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <RefreshCw size={14} className="animate-spin" />
                  <span>AVID is formulating response & logging event...</span>
                </p>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Quick Suggestion Chips */}
          <div className="chat-chips">
            {SUGGESTIONS.map((chip, idx) => (
              <button key={idx} className="chip-btn" onClick={() => handleSendMessage(chip)}>
                {chip}
              </button>
            ))}
          </div>

          {/* Chat Input Bar */}
          <form 
            className="chat-input-bar" 
            onSubmit={(e) => { e.preventDefault(); handleSendMessage(); }}
          >
            <input 
              type="text" 
              placeholder="Ask about skills, projects, architecture..." 
              className="chat-input"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
            />
            <button type="submit" className="chat-send-btn" disabled={!inputMessage.trim() || isLoading}>
              <Send size={16} />
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
