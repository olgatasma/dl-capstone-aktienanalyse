"""Berichte in Abschnitte teilen, Embeddings, passende Stellen abrufen, LLM mit anonymisierten Namen fragen.

Verantwortlich: Teil 3
"""


def anonymize(text: str, names: list[str]) -> str:
    """Ersetzt Firmennamen und Ticker durch FIRMA_X, damit das LLM die Firma nicht erkennt."""
    for n in sorted(names, key=len, reverse=True):
        text = text.replace(n, "FIRMA_X")
    return text
