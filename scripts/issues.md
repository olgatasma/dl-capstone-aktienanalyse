# Aufgaben als GitHub-Issues

Jede Zeile wird ein Issue. Automatisch anlegen mit `bash scripts/create_issues.sh` (braucht die GitHub CLI `gh`, einmal `gh auth login`), oder von Hand kopieren.

## Phase 1: Start (bis 28.12.), alle
- Festlegungen im README gemeinsam bestätigen (Zielgröße, Zeiträume, Suchraum)
- Repo-Rechte vergeben, main schützen
- Datenzugang testen: FNSPID, yfinance, SEC EDGAR

## Teil 1: Kurse, Prognose und Test
- S&P-500-Zusammensetzung je Datum laden (universe.csv)
- Kurse laden, ret, excess_ret und target berechnen (prices.parquet)
- Baselines: häufigste Klasse, Richtung von gestern, logistische Regression
- LSTM nur mit Kursen
- LSTM mit Kursen plus Textsignalen
- Evaluation: Trefferquote, ausgewogene Accuracy, Abdeckung, McNemar, Bootstrap
- Optional: Handelsstrategie gegen Index und Zufall nach Kosten

## Teil 2: Nachrichten
- FNSPID laden, Lizenz prüfen, Zeitzone klären
- Nachrichten dem Handelstag zuordnen (to_trading_day)
- Firmen erkennen mit BERT-NER und Tickern zuordnen
- Stichprobe von 50 Artikeln von Hand prüfen
- FinBERT mit LoRA auf Financial PhraseBank
- Signale je Aktie und Tag (news_signals.parquet)

## Teil 3: Berichte und Begründung
- SEC EDGAR anbinden (10-K, 10-Q, 8-K)
- Berichte dem Handelstag zuordnen (to_trading_day)
- RAG: Abschnitte, Embeddings, Abruf
- LLM mit anonymisierten Namen, Belegstellen prüfen
- Merkmale je Aktie und Tag (report_signals.parquet)
- Begründung je Prognose mit Quellen
- Streamlit-Demo mit Hinweis keine Anlageberatung

## Abgabe (bis 22.01.)
- Bericht: jeder seinen Teil, gemeinsam Einleitung, Diskussion, Fazit
- README fertig, Notebooks mit Restart & Run All
- Präsentation
- Beitragsnachweis
