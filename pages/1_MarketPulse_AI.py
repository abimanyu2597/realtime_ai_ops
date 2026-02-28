# pages/1_MarketPulse_AI.py

import time
import streamlit as st
import pandas as pd
import plotly.express as px

from core.ui import apply_theme
from core.refresh import realtime_sidebar
from core.market import fetch_crypto_binance
from core.alerts import push_alert, recent_alerts
from core.llm import llm_chat

st.set_page_config(page_title="MarketPulse AI (Crypto)", layout="wide")
apply_theme()

st.title("MarketPulse AI — Crypto")
st.caption("Realtime crypto dashboard: live prices + alert rules + AI Copilot (Binance public prices).")

refresh_ms, paused = realtime_sidebar(default_ms=2500)

# ----------------------------
# Sidebar controls
# ----------------------------
st.sidebar.subheader("Crypto Watchlist")
crypto_txt = st.sidebar.text_area(
    "Symbols (comma-separated)", "BTCUSDT,ETHUSDT,SOLUSDT"
).replace(" ", "")
symbols = [s for s in crypto_txt.split(",") if s]

st.sidebar.subheader("Alert Rule")
rule_symbol = st.sidebar.selectbox("Symbol", symbols if symbols else ["BTCUSDT"])
op = st.sidebar.selectbox("Operator", [">", "<"])
thr = st.sidebar.number_input("Threshold", value=70000.0)

# ----------------------------
# Fetch data
# ----------------------------
df = fetch_crypto_binance(symbols) if symbols else pd.DataFrame(columns=["symbol", "price", "error"])

left, right = st.columns([2.25, 1.05], gap="large")

with left:
    st.subheader("Live Prices")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption(f"Updated at {time.strftime('%H:%M:%S')} • refresh {refresh_ms} ms")

    ok = df.copy()
    if "price" in ok.columns:
        ok = ok.dropna(subset=["price"])
    if not ok.empty:
        st.subheader("Snapshot Chart")
        st.plotly_chart(px.bar(ok, x="symbol", y="price"), use_container_width=True)
    else:
        st.info("No valid price data yet. Check symbols or network.")

with right:
    st.subheader("Alerts")
    alerts = recent_alerts(20)
    if alerts:
        adf = pd.DataFrame(alerts, columns=["ts", "source", "severity", "title", "details"])
        st.dataframe(adf, use_container_width=True, hide_index=True)
    else:
        st.caption("No alerts yet.")

    st.divider()

    st.subheader("AI Copilot")
    st.caption("Summarizes movements + suggests what to watch.")

    if st.button("Generate AI summary", use_container_width=True, disabled=df.empty):
        system = "You are a sharp crypto market analyst. Be concise. No hype. Label uncertainty."
        user = f"""
Live snapshot:
{df.to_csv(index=False)}

Return:
1) What moved (facts)
2) Key observation (1-2 lines)
3) Risk note (1 line)
4) What to watch next (3 bullets)
"""
        st.session_state["mp_ai"] = llm_chat(system, user, temperature=0.2, max_tokens=350)

    st.write(st.session_state.get("mp_ai", ""))

# ----------------------------
# Alert trigger (de-duped)
# ----------------------------
if not df.empty and rule_symbol in df["symbol"].values:
    price = df.loc[df["symbol"] == rule_symbol, "price"].iloc[0]
    if price is not None:
        hit = (price > thr) if op == ">" else (price < thr)
        key = f"rule_{rule_symbol}_{op}_{thr}"
        prev = st.session_state.get(key, False)

        if hit and not prev:
            push_alert("market", "high", f"{rule_symbol} crossed {op} {thr}", f"price={price}")
            st.session_state[key] = True

        if not hit:
            st.session_state[key] = False