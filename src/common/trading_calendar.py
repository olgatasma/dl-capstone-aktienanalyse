"""Handelstag-Zuordnung, die einzige Stelle im Projekt für diese Regel.

Regel aus der Aufgabe: Informationen werden erst ab ihrem Veröffentlichungszeitpunkt genutzt,
Nachrichten nach Börsenschluss zählen für den nächsten Handelstag.

Umsetzung: Eine Information zählt für den ersten Handelstag, dessen Börsenschluss NACH ihrer
Veröffentlichung liegt. Damit sind Wochenenden, Feiertage und verkürzte Handelstage
(z. B. Schluss um 13:00 Uhr) automatisch richtig.

Wichtig für die Zielgröße: Ein Merkmal mit trading_day = t darf nur die Rendite von t nach t+1
vorhersagen, nie die Rendite am Tag t selbst.
"""
from functools import lru_cache

import pandas as pd
import pandas_market_calendars as mcal

TZ = "America/New_York"


@lru_cache(maxsize=4)
def _schedule(start: str = "2015-01-01", end: str = "2025-12-31", calendar: str = "XNYS") -> pd.DataFrame:
    return mcal.get_calendar(calendar).schedule(start_date=start, end_date=end)


def trading_days(start: str, end: str) -> pd.DatetimeIndex:
    """Alle Handelstage zwischen start und end (inklusive)."""
    s = _schedule()
    return s.loc[start:end].index


def to_trading_day(published) -> pd.Series | pd.Timestamp:
    """Ordnet Veröffentlichungszeitpunkte dem ersten nutzbaren Handelstag zu.

    published: einzelner Zeitstempel oder pd.Series. Zeitstempel ohne Zeitzone gelten als UTC
    (so liefert FNSPID sie in der Regel; beim Laden prüfen und im Bericht nennen).
    Rückgabe: Datum des Handelstags (ohne Uhrzeit, ohne Zeitzone).
    """
    single = not isinstance(published, pd.Series)
    ts = pd.Series([published]) if single else published
    ts = pd.to_datetime(ts, utc=False)
    if ts.dt.tz is None:
        ts = ts.dt.tz_localize("UTC")
    ts = ts.dt.tz_convert("UTC")

    closes = _schedule()["market_close"]  # Börsenschluss je Handelstag, in UTC
    close_values = closes.dt.tz_convert("UTC").values
    pos = close_values.searchsorted(ts.values, side="right")
    if (pos >= len(closes)).any():
        raise ValueError("Zeitstempel liegt nach dem Ende des Kalenders, _schedule() erweitern.")
    result = pd.Series(closes.index[pos], index=ts.index).dt.normalize()
    return result.iloc[0] if single else result


def next_trading_day(day) -> pd.Timestamp:
    """Der Handelstag nach day (für die Zielgröße t+1)."""
    idx = _schedule().index
    pos = idx.searchsorted(pd.Timestamp(day).normalize(), side="right")
    return idx[pos]
