import time
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

from core.ui import apply_theme
from core.refresh import realtime_sidebar
from core.ml import psi, insert_metric, read_metrics
from core.alerts import push_alert, recent_alerts
from core.llm import llm_chat

st.set_page_config(page_title="ModelGuard Live", layout="wide")
apply_theme()

st.title("ModelGuard Live")
st.caption("Realtime MLOps console: latency, error rate, drift + AI degradation explainer.")

refresh_ms, paused = realtime_sidebar(default_ms=5000)

st.sidebar.subheader("Model")
model = st.sidebar.text_input("Model name", "credit_risk_v1")
demo = st.sidebar.toggle("Simulate incoming traffic", value=True)

st.sidebar.subheader("Alert thresholds")
lat_thr = st.sidebar.number_input("p95 latency (ms)", value=250.0)
drift_thr = st.sidebar.number_input("Drift PSI", value=0.2)
err_thr = st.sidebar.number_input("Error rate", value=0.08)

# reference baseline
if "ref" not in st.session_state:
    st.session_state.ref = np.random.normal(0, 1, 5000)
if "cur" not in st.session_state:
    st.session_state.cur = []

# simulate incoming metrics
if demo and not paused:
    # simulate a shift sometimes
    shift = 0.0 if np.random.rand() > 0.18 else np.random.uniform(0.8, 1.6)
    new = np.random.normal(shift, 1.0, 240)
    st.session_state.cur.extend(new.tolist())
    st.session_state.cur = st.session_state.cur[-5000:]
    cur_arr = np.array(st.session_state.cur, dtype=float)
    drift = psi(st.session_state.ref, cur_arr, bins=10) if len(cur_arr) >= 250 else float("nan")

    p95 = float(np.random.lognormal(mean=4.25, sigma=0.30))  # demo ms-ish
    err = float(np.clip(np.random.normal(0.03 + (0.04 if shift else 0.0), 0.015), 0, 0.3))

    insert_metric(model, p95_latency_ms=p95, error_rate=err, drift_score=drift)

rows = read_metrics(model, limit=240)
df = pd.DataFrame(rows, columns=["ts","p95_latency_ms","error_rate","drift_score"])

if df.empty:
    st.info("No metrics yet. Enable demo traffic.")
    st.stop()

latest = df.iloc[-1]
k1, k2, k3, k4 = st.columns(4)
k1.metric("p95 latency (ms)", f"{latest.p95_latency_ms:.1f}")
k2.metric("Error rate", f"{latest.error_rate*100:.2f}%")
k3.metric("Drift (PSI)", "NaN" if pd.isna(latest.drift_score) else f"{latest.drift_score:.3f}")

status = "Healthy"
if latest.p95_latency_ms > lat_thr or latest.error_rate > err_thr or (not pd.isna(latest.drift_score) and latest.drift_score > drift_thr):
    status = "Degraded"
k4.markdown(f"<span class='rt-badge'>{status}</span>", unsafe_allow_html=True)

# alerts
if latest.p95_latency_ms > lat_thr:
    push_alert("ml", "high", f"{model} latency breach", f"p95={latest.p95_latency_ms:.1f} > {lat_thr}")
if latest.error_rate > err_thr:
    push_alert("ml", "high", f"{model} error rate breach", f"err={latest.error_rate:.3f} > {err_thr}")
if (not pd.isna(latest.drift_score)) and latest.drift_score > drift_thr:
    push_alert("ml", "high", f"{model} drift breach", f"psi={latest.drift_score:.3f} > {drift_thr}")

st.divider()

c1, c2 = st.columns([2.2, 1.2])
with c1:
    st.subheader("Trends")
    st.plotly_chart(px.line(df, x="ts", y="p95_latency_ms"), use_container_width=True)
    st.plotly_chart(px.line(df, x="ts", y="error_rate"), use_container_width=True)
    st.plotly_chart(px.line(df, x="ts", y="drift_score"), use_container_width=True)

with c2:
    st.subheader("Alerts")
    st.dataframe(pd.DataFrame(recent_alerts(25), columns=["ts","source","severity","title","details"]),
                 use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("AI Explainer")
    if st.button("Explain degradation", use_container_width=True):
        system = "You are an MLOps expert. Be concise, practical, and label uncertainty."
        user = f"""
Model: {model}
Latest: p95_latency_ms={latest.p95_latency_ms:.2f}, error_rate={latest.error_rate:.4f}, drift_score={latest.drift_score}

Recent sample (last 12 rows):
{df.tail(12).to_csv(index=False)}

Return:
1) What changed (facts)
2) Likely causes (ranked)
3) Checks to run (bullet list)
4) Recommended action (rollback/retrain/feature pipeline investigation)
"""
        st.session_state.ml_ai = llm_chat(system, user, temperature=0.2, max_tokens=450)

    st.write(st.session_state.get("ml_ai",""))