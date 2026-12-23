"""LSTM für Kurse allein und für Kurse plus Textsignale.

Verantwortlich: Teil 1
"""


import torch.nn as nn


class PriceLSTM(nn.Module):
    """TODO: Eingabe (batch, fenster_tage, merkmale), Ausgabe Wahrscheinlichkeit für target = 1."""

    def __init__(self, n_features: int, hidden: int = 64):
        super().__init__()
        self.lstm = nn.LSTM(n_features, hidden, batch_first=True)
        self.head = nn.Linear(hidden, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        return self.head(out[:, -1]).squeeze(-1)
