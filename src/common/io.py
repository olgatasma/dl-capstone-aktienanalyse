"""Laden und Speichern der Schnittstellen-Dateien mit Prüfung der Spalten."""
from pathlib import Path

import pandas as pd

from .config import ROOT

SCHEMAS = {
    "universe": ["date", "ticker"],
    "prices": ["trading_day", "ticker", "close_adj", "ret", "excess_ret", "target"],
    "news_signals": ["trading_day", "ticker", "n_news", "sent_mean", "sent_pos_share", "sent_neg_share", "news_ids"],
    "report_signals": ["trading_day", "ticker", "filing_type", "quelle"],  # plus eigene Merkmale
    "predictions": ["trading_day", "ticker", "modell", "seed", "prob_up", "pred", "abstain"],
}


def check_schema(df: pd.DataFrame, name: str) -> None:
    missing = [c for c in SCHEMAS[name] if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: Spalten fehlen: {missing}")


def save(df: pd.DataFrame, name: str, folder: str | Path = ROOT / "data" / "processed") -> Path:
    check_schema(df, name)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (f"{name}.csv" if name in ("universe", "predictions") else f"{name}.parquet")
    df.to_csv(path, index=False) if path.suffix == ".csv" else df.to_parquet(path, index=False)
    return path


def load(name: str, folder: str | Path = ROOT / "data" / "processed") -> pd.DataFrame:
    folder = Path(folder)
    csv, pq = folder / f"{name}.csv", folder / f"{name}.parquet"
    df = pd.read_csv(csv) if csv.exists() else pd.read_parquet(pq)
    check_schema(df, name)
    return df


def load_example(name: str) -> pd.DataFrame:
    """Beispieldatei aus examples/ (erfundene Werte), zum Arbeiten bevor echte Daten da sind."""
    df = pd.read_csv(ROOT / "examples" / f"{name}.csv")
    check_schema(df, name)
    return df
