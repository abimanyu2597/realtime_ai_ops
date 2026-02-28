import streamlit as st

def apply_theme():
    st.markdown(
        """
        <style>
          .block-container { padding-top: 1.2rem; padding-bottom: 2rem; }
          [data-testid="stSidebar"] { padding-top: 1rem; }
          .rt-card {
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 16px;
            padding: 14px 16px;
            background: rgba(255,255,255,0.02);
          }
          .rt-muted { opacity: 0.75; font-size: 0.92rem; }
          .rt-badge {
            display: inline-block; padding: 4px 10px;
            border-radius: 999px; font-size: 0.85rem;
            border: 1px solid rgba(255,255,255,0.12);
            background: rgba(255,255,255,0.03);
          }
          .rt-title { font-size: 1.35rem; font-weight: 650; margin-bottom: 0.1rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )

def topbar(title: str, subtitle: str):
    st.markdown(f"<div class='rt-title'>{title}</div>", unsafe_allow_html=True)
    st.caption(subtitle)

def card(title: str, body_md: str, badge: str | None = None):
    b = f"<span class='rt-badge'>{badge}</span>" if badge else ""
    st.markdown(
        f"""
        <div class="rt-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;">
            <div style="font-weight:650;">{title}</div>
            <div>{b}</div>
          </div>
          <div class="rt-muted" style="margin-top:8px;">{body_md}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )