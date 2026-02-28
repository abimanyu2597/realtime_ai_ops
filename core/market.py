# core/market.py
import requests
import pandas as pd
import streamlit as st

def _to_float(x):
    try:
        if x is None:
            return None
        return float(str(x).strip())
    except Exception:
        return None

@st.cache_data(ttl=3)
def fetch_crypto_binance(symbols: list[str]) -> pd.DataFrame:
    rows = []
    for sym in symbols:
        sym = sym.strip()
        if not sym:
            continue
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={sym}"
        try:
            r = requests.get(url, timeout=8)
            if r.status_code == 200:
                j = r.json()
                rows.append({"symbol": sym, "price": _to_float(j.get("price")), "error": ""})
            else:
                rows.append({"symbol": sym, "price": None, "error": f"HTTP {r.status_code}"})
        except Exception as e:
            rows.append({"symbol": sym, "price": None, "error": str(e)})
    return pd.DataFrame(rows)