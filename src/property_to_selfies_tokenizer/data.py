from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class SELFIESData:
    selfies: list[str]


def load_selfies_data(csv_path: str | Path, selfies_column: str = "SELFIES") -> SELFIESData:
    df = pd.read_csv(Path(csv_path).expanduser())
    if selfies_column not in df.columns:
        raise ValueError(f"SELFIES column {selfies_column!r} not found.")

    selfies = df[selfies_column].dropna().astype(str).tolist()
    return SELFIESData(selfies=selfies)
