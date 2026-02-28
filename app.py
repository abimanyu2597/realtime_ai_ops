import streamlit as st
from core.ui import apply_theme, topbar
from core.db import init_db

st.set_page_config(page_title="Realtime AI Ops", layout="wide")
apply_theme()
init_db()

topbar(
    title="Realtime AI Ops",
    subtitle="MarketPulse AI • IncidentCopilot • ModelGuard Live",
)

st.markdown(
    """
    ### What this app is
    - **MarketPulse AI:** live prices + alert rules + AI “what changed / why”
    - **IncidentCopilot:** realtime logs + incident detection + AI RCA + runbook steps
    - **ModelGuard Live:** drift + latency + error rate + AI degradation explainer

    Use the left sidebar to open each page.
    """
)