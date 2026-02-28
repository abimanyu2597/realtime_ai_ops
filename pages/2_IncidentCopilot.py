import time
import pandas as pd
import streamlit as st

from core.ui import apply_theme
from core.refresh import realtime_sidebar
from core.logs import tail_lines, detect_incident
from core.alerts import push_alert, recent_alerts
from core.llm import llm_chat

st.set_page_config(page_title="IncidentCopilot", layout="wide")
apply_theme()

st.title("IncidentCopilot")
st.caption("Realtime log monitor + incident detection + AI RCA + runbook steps.")

refresh_ms, paused = realtime_sidebar(default_ms=1500)

st.sidebar.subheader("Log source")
log_path = st.sidebar.text_input("Log file path", "app.log")
n_lines = st.sidebar.slider("Tail lines", 100, 3000, 500, step=100)

st.sidebar.subheader("Incident detection")
regex = st.sidebar.text_input("Trigger regex", r"(ERROR|Exception|Traceback| 5\d{2} )")
cooldown = st.sidebar.number_input("Alert cooldown (sec)", value=30, min_value=5)

lines = tail_lines(log_path, n=n_lines)

left, right = st.columns([2.2, 1.2])

with left:
    st.subheader(f"Live log stream: {log_path}")
    st.caption(f"Updated at {time.strftime('%H:%M:%S')} • refresh {refresh_ms} ms")
    if lines:
        st.code("\n".join(lines[-350:]), language="text")
    else:
        st.info("No log file found. Create app.log and write logs into it.")

with right:
    st.subheader("Incidents + Copilot")

    # incident trigger
    if lines:
        hit, sample = detect_incident(lines, regex)
        now = time.time()
        last = st.session_state.get("inc_last", 0.0)
        if hit and (now - last) >= cooldown:
            push_alert("incident", "high", "Incident pattern detected", sample)
            st.session_state["inc_last"] = now

    alerts = [a for a in recent_alerts(25) if a[1] in ("incident","log")]
    if alerts:
        st.dataframe(pd.DataFrame(alerts, columns=["ts","source","severity","title","details"]),
                     use_container_width=True, hide_index=True)
    else:
        st.caption("No incidents yet.")

    st.divider()
    st.caption("AI RCA (reads last ~120 lines).")
    if st.button("Analyze & suggest runbook", use_container_width=True, disabled=not bool(lines)):
        context = "\n".join(lines[-120:])
        system = "You are an SRE incident commander. Be concrete. Prefer checklists. Avoid guessing; label assumptions."
        user = f"Logs:\n{context}\n\nReturn:\n1) Incident summary\n2) Likely cause hypotheses (ranked)\n3) Immediate actions checklist\n4) Next 30 min plan\n5) Draft Slack update (2-3 lines)"
        st.session_state.inc_ai = llm_chat(system, user, temperature=0.2, max_tokens=450)
    st.write(st.session_state.get("inc_ai",""))