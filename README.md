🚀 Realtime AI Ops Platform

A production-style real-time monitoring platform built with Streamlit + AI Copilot (Groq LLM).

This application demonstrates how to combine:

📊 Real-time market monitoring

🚨 Incident detection & log analysis

📈 ML model performance monitoring

🤖 AI-powered Copilot explanations

🧠 Clean modular architecture

Designed for senior data scientists, AI engineers, and MLOps practitioners.

📌 Project Overview

Realtime AI Ops contains three independent real-time dashboards inside one Streamlit application:

1️⃣ MarketPulse AI

Crypto monitoring + AI-generated market insight

2️⃣ IncidentCopilot

Real-time log monitoring + AI root cause analysis

3️⃣ ModelGuard Live

ML model health monitoring + drift detection + AI degradation explanation

🏗 Architecture
realtime_ai_ops/
│
├── app.py                          # Entry point
│
├── pages/
│   ├── 1_MarketPulse_AI.py         # Crypto dashboard
│   ├── 2_IncidentCopilot.py        # Log monitoring
│   └── 3_ModelGuard_Live.py        # ML monitoring
│
├── core/
│   ├── ui.py                       # Styling + layout
│   ├── refresh.py                  # Real-time polling logic
│   ├── market.py                   # Market data ingestion
│   ├── logs.py                     # Log parsing utilities
│   ├── ml.py                       # Drift + metrics logic
│   ├── alerts.py                   # Alert engine
│   ├── db.py                       # SQLite storage
│   └── llm.py                      # Groq/OpenAI LLM integration
│
├── data/                           # SQLite DB (auto-created)
├── requirements.txt
├── .gitignore
└── README.md
📊 Page 1 — MarketPulse AI
What it does

Fetches live crypto prices (Binance public API)

Displays snapshot charts

Supports threshold-based alerts

Generates AI market summaries using Groq LLM

Real-time logic

st_autorefresh() polling

API caching to avoid overload

Alert de-duplication logic

AI Copilot

Returns:

What moved

Key observation

Risk note

What to watch next

🚨 Page 2 — IncidentCopilot
What it does

Tails real-time log file (app.log)

Detects error patterns

Generates incident alerts

AI-driven root cause analysis

Suggests runbook steps

Detection logic

Regex-based incident trigger

Cooldown window

Stores alerts in SQLite

AI RCA returns:

Incident summary

Likely root causes (ranked)

Immediate action checklist

30-minute response plan

Slack update draft

📈 Page 3 — ModelGuard Live
What it does

Monitors ML model metrics:

p95 latency

error rate

drift score (PSI)

Displays trend charts

Triggers alerts when thresholds breach

AI explanation for degradation

Drift logic

Population Stability Index (PSI)

Reference vs current feature distribution

AI Explainer returns:

What changed

Likely causes

Checks to run

Recommended action (rollback / retrain / investigate)

⚙️ Technology Stack
Layer	Tech
Frontend	Streamlit
Charts	Plotly
Storage	SQLite
Market Data	Binance Public API
LLM	Groq (Llama 3.3)
Language	Python 3.11
🔧 Installation
1️⃣ Clone Repository
git clone https://github.com/abimanyu2597/realtime_ai_ops.git
cd realtime_ai_ops
2️⃣ Create Virtual Environment
python3 -m venv .venv
source .venv/bin/activate

Windows:

.\.venv\Scripts\activate
3️⃣ Create .env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
LLM_PROVIDER=groq
4️⃣ Install Dependencies
pip install -r requirements.txt
5️⃣ Run Application
streamlit run app.py
🔄 Real-Time Design Pattern

This project demonstrates three real-time patterns:

Polling Model (MarketPulse)

UI refresh + cached API calls

File Tail Monitoring (IncidentCopilot)

Continuously reading last N lines

Metric Ingestion Simulation (ModelGuard)

Simulated live metric insertion + drift comparison

🛡 Error Handling Strategy

Safe float conversions

Graceful API fallback

Missing key detection

SQLite persistence

Alert deduplication

Rate-limit-safe caching

🚀 Deployment
Streamlit Cloud

Push repo to GitHub

Go to https://share.streamlit.io

Select repository

Add secrets:

GROQ_API_KEY

GROQ_MODEL

LLM_PROVIDER

Deploy.

🧠 Why This Project Matters

This project demonstrates:

Real-time system thinking

MLOps monitoring concepts

Incident response automation

LLM integration in production analytics

Clean separation of concerns

Scalable architecture pattern

It is structured like an internal AI Ops platform.

🔮 Future Enhancements

WebSocket streaming instead of polling

Portfolio PnL analytics

Kafka ingestion

Prometheus integration

Slack alert notifications

RAG-based runbook retrieval

Multi-model monitoring

Kubernetes health monitoring

📜 License

MIT License

👨‍💻 Author

Raja Abimanyu
Senior Data Scientist | AI & ML Engineer
