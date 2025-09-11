"""HS code groupings for used-vehicle leakage analysis.

Defines narrow, core, and broad sets of HS prefixes that may capture
exports of used vehicles or their misclassified forms. Provides a helper
to append indicator variables for these sets to BACI data frames.
"""
from __future__ import annotations

from typing import Dict, List

import pandas as pd

# HS code prefixes representing different coverage levels
HS_CODE_SETS: Dict[str, List[str]] = {
    "narrow": ["8703"],
    "core": ["8702", "8703", "8704", "8705", "8711", "8716"],
    "broad": [
        "8702", "8703", "8704", "8705", "8711", "8716",
        "8706", "8707", "8708", "7204", "8408",
    ],
}

BROAD_PREFIXES = HS_CODE_SETS["broad"]


def add_hs_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Append indicator variables for HS code sets to a BACI frame."""
    k = df["k"].astype(str)
    for name, prefixes in HS_CODE_SETS.items():
        df[f"is_{name}"] = k.str.startswith(tuple(prefixes)).astype(int)
    return df
