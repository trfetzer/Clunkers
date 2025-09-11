"""Analysis of export-side leakage of scrapped vehicles.

This module sketches functions to measure whether domestic scrappage schemes
lead to increased exports of used vehicles. It supports multiple HS code
definitions (narrow/core/broad) to detect leakage signals at different levels.
It relies on BACI trade data and is written as analytical code only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Dict, Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from linearmodels import PanelOLS

from .hs_codes import HS_CODE_SETS, BROAD_PREFIXES, add_hs_indicators


@dataclass
class SchemeEvent:
    """Information about a cash-for-clunkers scheme.

    Attributes
    ----------
    country : str
        ISO3 exporter code.
    start_year : int
        First year of the scheme.
    """

    country: str
    start_year: int


def load_baci(years: Iterable[int], data_dir: str) -> pd.DataFrame:
    """Load BACI CSV files for selected years and add HS indicators."""
    frames = []
    for year in years:
        path = f"{data_dir}/BACI_{year}.csv"
        frames.append(pd.read_csv(path, dtype={"k": str}))
    df = pd.concat(frames, ignore_index=True)
    mask = df["k"].str.startswith(tuple(BROAD_PREFIXES))
    df = df[mask]
    return add_hs_indicators(df)


def construct_export_panel(df: pd.DataFrame, schemes: List[SchemeEvent]) -> pd.DataFrame:
    """Create a panel with exporter, importer, product and year plus treatment flags."""
    panel = df.copy()
    for name in HS_CODE_SETS:
        panel[f"treated_{name}"] = 0
    for s in schemes:
        for name in HS_CODE_SETS:
            mask = (
                (panel["i"] == s.country)
                & (panel["t"] >= s.start_year)
                & (panel[f"is_{name}"] == 1)
            )
            panel.loc[mask, f"treated_{name}"] = 1
    return panel


def event_study_design(panel: pd.DataFrame, scheme: SchemeEvent, hs_indicator: str) -> pd.DataFrame:
    """Generate event-time indicators around a scheme start for a given HS set."""
    sub = panel[
        (panel["i"] == scheme.country) & (panel[hs_indicator] == 1)
    ].copy()
    sub["event_time"] = sub["t"] - scheme.start_year
    return sub


def export_leakage_models(panel: pd.DataFrame) -> Dict[str, Any]:
    """Run separate DiD regressions for each HS code set."""
    results: Dict[str, Any] = {}
    for name in HS_CODE_SETS:
        sub = panel[panel[f"is_{name}"] == 1].copy()
        sub = sub.set_index(["i", "t"])
        sub["log_q"] = np.log(sub["q"])
        exog = sm.add_constant(sub[f"treated_{name}"])
        mod = PanelOLS(sub["log_q"], exog, entity_effects=True, time_effects=True)
        results[name] = mod.fit(cov_type="clustered", cluster_entity=True)
    return results


def triple_difference(panel: pd.DataFrame, weight_bins: pd.Series) -> None:
    """Sketch a triple-difference exploiting vehicle weight categories."""
    panel = panel.join(weight_bins, on="k")
    # The regression would interact treated_{set} * post * weight_bin.
    pass
