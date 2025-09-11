"""Analysis of export-side leakage of scrapped vehicles.

This module sketches functions to measure whether domestic
scrappage schemes lead to increased exports of used vehicles.
It relies on BACI trade data and is written as analytical code only.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

import pandas as pd


@dataclass
class SchemeEvent:
    """Information about a cash-for-clunkers scheme.

    Attributes
    ----------
    country : str
        ISO3 exporter code.
    start_year : int
        First year of the scheme.
    hs_codes : List[str]
        HS6 codes representing used vehicles.
    """

    country: str
    start_year: int
    hs_codes: List[str]


def load_baci(years: Iterable[int], data_dir: str) -> pd.DataFrame:
    """Load stacked BACI CSV files for selected years."""
    frames = []
    for year in years:
        path = f"{data_dir}/BACI_{year}.csv"
        frames.append(pd.read_csv(path))
    return pd.concat(frames, ignore_index=True)


def identify_used_vehicle_exports(df: pd.DataFrame, hs_codes: Iterable[str]) -> pd.DataFrame:
    """Filter BACI data for HS codes representing used vehicles."""
    return df[df["k"].isin(hs_codes)]


def construct_export_panel(df: pd.DataFrame, schemes: List[SchemeEvent]) -> pd.DataFrame:
    """Create a panel with exporter, importer, product and year."""
    panel = df.copy()
    panel["treated"] = 0
    for s in schemes:
        mask = (panel["i"] == s.country) & (panel["t"] >= s.start_year)
        panel.loc[mask, "treated"] = 1
    return panel


def event_study_design(panel: pd.DataFrame, scheme: SchemeEvent) -> pd.DataFrame:
    """Generate event-time indicators around a scheme start."""
    sub = panel[panel["i"] == scheme.country].copy()
    sub["event_time"] = sub["t"] - scheme.start_year
    return sub


def export_leakage_model(panel: pd.DataFrame) -> None:
    """Placeholder for panel regression using statsmodels or linearmodels.

    Example specification:
    log_q_itjk = alpha_i + gamma_t + beta * treated_it + epsilon
    """
    # Code to set up the regression would go here.
    pass


def triple_difference(panel: pd.DataFrame, weight_bins: pd.Series) -> None:
    """Sketch a triple-difference exploiting vehicle weight categories."""
    panel = panel.join(weight_bins, on="k")
    # The regression would interact treated * post * weight_bin.
    pass

