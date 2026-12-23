"""Konfiguration laden. Alle Teile nutzen load_config() statt fester Werte im Code."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def load_config(path: str | Path = ROOT / "configs" / "config.yaml") -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def split_of(day, cfg: dict) -> str:
    """Gibt 'train', 'val', 'test' oder 'ausserhalb' für einen Handelstag zurück."""
    import pandas as pd

    d = pd.Timestamp(day).normalize()
    for name in ("train", "val", "test"):
        start, end = cfg["zeitraum"][name]
        if pd.Timestamp(start) <= d <= pd.Timestamp(end):
            return name
    return "ausserhalb"
