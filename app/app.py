"""Demo: Prognose, Begründung und Quellen je Aktie und Tag. Verantwortlich: Teil 3.

Start: streamlit run app/app.py
"""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

st.set_page_config(page_title="Capstone Aktienanalyse")
st.warning("Nur Simulation, kein echtes Geld, keine Anlageberatung.")
st.title("Aktienanalyse: Prognose mit Begründung")

pred_path = ROOT / "data" / "processed" / "predictions.csv"
if not pred_path.exists():
    pred_path = ROOT / "examples" / "predictions.csv"
    st.info("Zeigt Beispieldaten (erfunden), bis echte Prognosen vorliegen.")
preds = pd.read_csv(pred_path)

ticker = st.selectbox("Aktie", sorted(preds["ticker"].unique()))
day = st.selectbox("Handelstag", sorted(preds.loc[preds.ticker == ticker, "trading_day"].unique()))
row = preds[(preds.ticker == ticker) & (preds.trading_day == day)]
st.dataframe(row)
st.subheader("Begründung und Quellen")
st.write("TODO Teil 3: Text aus src/reports/explain.py mit Links zu Nachrichten und Berichtsstellen.")
