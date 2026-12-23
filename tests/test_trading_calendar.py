"""Prüft die Handelstag-Regel. Ausführen mit: pytest"""
import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.common.trading_calendar import next_trading_day, to_trading_day  # noqa: E402

NY = "America/New_York"


def ny(s):
    return pd.Timestamp(s, tz=NY)


def test_vor_boersenschluss_zaehlt_heute():
    assert to_trading_day(ny("2022-03-15 15:59")) == pd.Timestamp("2022-03-15")


def test_nach_boersenschluss_zaehlt_morgen():
    assert to_trading_day(ny("2022-03-15 16:00")) == pd.Timestamp("2022-03-16")


def test_vor_boersenoeffnung_zaehlt_heute():
    assert to_trading_day(ny("2022-03-15 07:00")) == pd.Timestamp("2022-03-15")


def test_freitagabend_zaehlt_montag():
    assert to_trading_day(ny("2022-03-18 18:00")) == pd.Timestamp("2022-03-21")


def test_wochenende_zaehlt_montag():
    assert to_trading_day(ny("2022-03-19 12:00")) == pd.Timestamp("2022-03-21")


def test_feiertag_karfreitag():
    assert to_trading_day(ny("2022-04-15 10:00")) == pd.Timestamp("2022-04-18")


def test_verkuerzter_tag_nach_13_uhr():
    # 25.11.2022 (Tag nach Thanksgiving) schließt um 13:00 Uhr
    assert to_trading_day(ny("2022-11-25 14:00")) == pd.Timestamp("2022-11-28")


def test_utc_ohne_zeitzone():
    # 21:30 UTC = 17:30 New York (Sommerzeit) -> nächster Tag
    assert to_trading_day(pd.Timestamp("2022-06-01 21:30")) == pd.Timestamp("2022-06-02")


def test_series():
    s = pd.Series([ny("2022-03-15 10:00"), ny("2022-03-15 20:00")])
    assert list(to_trading_day(s)) == [pd.Timestamp("2022-03-15"), pd.Timestamp("2022-03-16")]


def test_next_trading_day():
    assert next_trading_day("2022-03-18") == pd.Timestamp("2022-03-21")
