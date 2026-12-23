# Capstone Deep Learning: Aktienanalyse

> **Hinweis:** Nur Simulation, kein echtes Geld, **keine Anlageberatung**.

Team: Abdullah Bayram Tayar, Hamza Tayar, Olga Tasmali
Kurs: Deep Learning, Master Wirtschaftsinformatik, HHN, WiSe 2026/27
Abgabe: 24.01.2027

## Prüffrage

Verbessern Textsignale (Nachrichten und Unternehmensberichte) die Prognose gegenüber reinen Kursdaten, wenn nichts aus der Zukunft einfließt?

## Festlegungen

| Punkt | Festlegung |
|---|---|
| Zielgröße | Richtung der Überrendite gegenüber dem S&P 500 am nächsten Handelstag (1 = besser als der Markt) |
| Suchraum | S&P 500, Zusammensetzung zum jeweiligen Datum, englische Nachrichten aus FNSPID |
| Zeiträume | Training 2018 bis 2020, Validierung 2021, Test 2022 bis 2023 (siehe `configs/config.yaml`) |
| Handelstag-Regel | Eine Information zählt für den ersten Handelstag, dessen Börsenschluss nach ihrer Veröffentlichung liegt (nach 16:00 Uhr New York → nächster Handelstag) |
| LLM-Wissen | Firmennamen und Börsenkürzel werden in LLM-Prompts anonymisiert |

## Aufteilung

| Teil | Inhalt | Technologie | Ordner | Notebook |
|---|---|---|---|---|
| 1 | Kurse, Prognose und Test | LSTM, Baselines | `src/prices/`, `src/model/`, `src/eval/` | `01_kurse_baselines`, `04_prognose_evaluation` |
| 2 | Nachrichten | BERT (NER), FinBERT mit LoRA | `src/news/` | `02_nachrichtensignal` |
| 3 | Berichte und Begründung | RAG, LLM-Prompting | `src/reports/`, `app/` | `03_berichte_rag` |

Gemeinsam genutzt: `src/common/` (Handelstag-Zuordnung, Laden und Speichern, Konfiguration).

## Schnittstellen

Alle Dateien haben die Spalten `ticker` und `trading_day`. Beispiele im richtigen Format liegen in `examples/` (erfundene Werte).

| Datei | Von | Spalten |
|---|---|---|
| `universe.csv` | Teil 1 | date, ticker |
| `prices.parquet` | Teil 1 | trading_day, ticker, close_adj, ret, excess_ret, target |
| `news_signals.parquet` | Teil 2 | trading_day, ticker, n_news, sent_mean, sent_pos_share, sent_neg_share, news_ids |
| `report_signals.parquet` | Teil 3 | trading_day, ticker, filing_type, (Merkmale), quelle |
| `predictions.csv` | Teil 1 | trading_day, ticker, modell, seed, prob_up, pred, abstain |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # eigene Schlüssel eintragen, .env nie committen
pytest                           # prüft die Handelstag-Regel
```

## Ablauf

1. `notebooks/01_kurse_baselines.ipynb` (Teil 1)
2. `notebooks/02_nachrichtensignal.ipynb` (Teil 2)
3. `notebooks/03_berichte_rag.ipynb` (Teil 3)
4. `notebooks/04_prognose_evaluation.ipynb` (Teil 1, nutzt alles)
5. Demo: `streamlit run app/app.py` (Teil 3)

## Datenquellen

- Kursdaten: yfinance (frei, nur für Forschung und Lehre)
- Nachrichten: FNSPID (Dong et al., 2024), Lizenz vor Nutzung prüfen
- Unternehmensberichte: SEC EDGAR (frei, User-Agent mit E-Mail nötig)
- Financial PhraseBank (Malo et al., 2014) für das Stimmungsmodell

Rohdaten (`data/`), Modelldateien und Volltexte von Nachrichten sind **nicht** im Repository.

## Regeln im Team

- Direkt auf `main` pushen, aber vorher immer erst Sync/Pull machen
- Jeder arbeitet nur in seinen eigenen Ordnern, gemeinsame Dateien (`configs/`, README, `src/common/`) nur nach kurzer Absprache ändern
- Keine Dateien der anderen überschreiben, nur eigene ergänzen
- Vor dem Arbeiten mit der KI immer die aktuelle ZIP von `main` nehmen
- Aufgaben stehen in `scripts/issues.md`, erledigte Punkte dort abhaken
- Notebooks vor dem Commit mit Restart & Run All durchlaufen lassen
- Testzeitraum erst in Phase 4 und nur einmal auswerten
- Normalisierung nur auf Trainingsdaten berechnen, Daten nie zufällig über die Zeit mischen

## Fristen

| Phase | Frist |
|---|---|
| 1. Start | 28.12. |
| 2. Bausteine | 09.01. |
| 3. Zusammenführen | 13.01. |
| 4. Test und Begründung | 16.01. |
| 5. Bericht und Präsentation | 22.01. |
| Abgabe | 24.01. |

## Was liegt wo (Olga: 23.12.2026)

| Ordner | Inhalt | Wer |
|---|---|---|
| `configs/` | config.yaml mit Zeiträumen, Seeds und Pfaden, bitte keine Daten fest in den Code schreiben | alle |
| `src/common/` | Sachen, die alle brauchen: Handelstag-Zuordnung, Laden/Speichern, Config | alle |
| `src/prices/` | Indexmitglieder und Kurse laden, Renditen und Zielgröße | Teil 1 |
| `src/model/` | Baselines und LSTM | Teil 1 |
| `src/eval/` | Kennzahlen und Tests | Teil 1 |
| `src/news/` | FNSPID, Firmenerkennung, FinBERT mit LoRA | Teil 2 |
| `src/reports/` | SEC-Berichte, RAG, Begründungen | Teil 3 |
| `notebooks/` | ein Notebook pro Teil, Nummer = Reihenfolge | jeder seins |
| `app/` | Streamlit-Demo | Teil 3 |
| `examples/` | kleine Beispieldateien mit ausgedachten Werten, damit wir parallel anfangen können | alle |
| `tests/` | Tests für die Handelstag-Regel, mit `pytest` starten | alle |
| `scripts/` | Aufgabenliste und Skript für die Issues | alle |
| `data/` | bleibt lokal, kommt nicht ins Repo | alle |

Die Dateien in src/ sind am Anfang nur Vorlagen mit TODO. Jeder füllt seine eigenen aus.
