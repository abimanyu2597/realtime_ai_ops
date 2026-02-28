import streamlit as st
from streamlit_autorefresh import st_autorefresh

def realtime_sidebar(default_ms: int = 10000):
    st.sidebar.subheader("Realtime")
    refresh_ms = st.sidebar.slider("Refresh interval (ms)", 1000, 60000, default_ms, step=1000)
    paused = st.sidebar.toggle("Pause updates", value=False)

    if not paused:
        st_autorefresh(interval=refresh_ms, key="rt_refresh")

    return refresh_ms, paused