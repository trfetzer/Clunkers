"""Link used vehicle exports to refined petroleum imports.

This module outlines how to connect the export of used vehicles
from scrappage-scheme countries to subsequent imports of refined
petroleum products in destination countries.
"""

from __future__ import annotations

import pandas as pd

PETROLEUM_HS_CODES = [
    "271012",  # light oils and preparations
    "271019",  # other oils from bituminous minerals
]


def load_petroleum_imports(baci: pd.DataFrame) -> pd.DataFrame:
    """Filter BACI for refined petroleum products using predefined HS codes."""
    return baci[baci["k"].isin(PETROLEUM_HS_CODES)].copy()


def link_used_cars_to_fuel(used_exports: pd.DataFrame, fuel_imports: pd.DataFrame) -> pd.DataFrame:
    """Merge used vehicle exports with fuel imports by importer-year."""
    exports = used_exports.groupby(["j", "t"])["q"].sum().reset_index()
    fuel = fuel_imports.groupby(["j", "t"])["q"].sum().reset_index()
    return exports.merge(fuel, on=["j", "t"], suffixes=("_used", "_fuel"))


def petroleum_event_study(linked: pd.DataFrame, scheme_year: int) -> pd.DataFrame:
    """Create event-time for fuel imports following vehicle export shocks."""
    linked = linked.copy()
    linked["event_time"] = linked["t"] - scheme_year
    return linked


def causal_chain_model(linked: pd.DataFrame) -> None:
    """Placeholder for regression connecting used car influx to fuel demand."""
    pass
