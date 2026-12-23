# examples/

Kleine Beispieldateien im vereinbarten Format. **Alle Werte sind erfunden** und dienen nur dazu,
dass jeder Teil schon arbeiten kann, bevor die echten Daten da sind.
Laden mit `from src.common.io import load_example`.

`report_signals.csv`: Pflichtspalten sind `trading_day`, `ticker`, `filing_type`, `quelle`. Die Merkmale dazwischen (hier `risiko_neu`, `umsatz_veraenderung`, `ton_llm`) legt Teil 3 fest.
`prices.csv`: `target` ist die Richtung von `excess_ret` am **nächsten** Handelstag.
