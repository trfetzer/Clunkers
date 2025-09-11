"""Import-side spillover analysis for used vehicle flows.

This module outlines code to study whether scrappage schemes in origin
countries lead to increased imports of used vehicles in other destinations.
It accommodates multiple HS code definitions and includes difference-in-
differences models by HS set.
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
class ConnectednessVariables:
    """Container for dyadic connectedness measures."""

    gps_euc_dist_ij: str = "gps_euc_dist_ij"
    contig: str = "contig"
    colony: str = "colony"
    scaled_sci: str = "scaled_sci"


def load_baci(years: Iterable[int], data_dir: str) -> pd.DataFrame:
    """Load BACI CSV files and append HS indicators."""
    frames = []
    for year in years:
        path = f"{data_dir}/BACI_{year}.csv"
        frames.append(pd.read_csv(path, dtype={"k": str}))
    df = pd.concat(frames, ignore_index=True)
    mask = df["k"].str.startswith(tuple(BROAD_PREFIXES))
    df = df[mask]
    return add_hs_indicators(df)


def load_connectedness(path: str) -> pd.DataFrame:
    """Load dyadic country connectedness measures."""
    return pd.read_csv(path)


def prepare_import_panel(baci: pd.DataFrame, connectedness: pd.DataFrame) -> pd.DataFrame:
    """Merge BACI imports with connectedness metrics."""
    df = baci.copy()
    df = df.merge(
        connectedness,
        left_on=["i", "j"],
        right_on=["exporter", "importer"],
        how="left",
    )
    return df


def difference_in_differences(
    panel: pd.DataFrame,
    treated_exporters: List[str],
    scheme_year: int,
) -> Dict[str, Any]:
    """Set up DiD models comparing treated vs. control exporters for each HS set."""
    results: Dict[str, Any] = {}
    for name in HS_CODE_SETS:
        sub = panel[panel[f"is_{name}"] == 1].copy()
        sub["treated"] = sub["i"].isin(treated_exporters).astype(int)
        sub["post"] = (sub["t"] >= scheme_year).astype(int)
        sub["treated_post"] = sub["treated"] * sub["post"]
        sub["pair"] = sub["i"] + "_" + sub["j"]
        sub = sub.set_index(["pair", "t"])
        sub["log_q"] = np.log(sub["q"])
        exog = sm.add_constant(sub[["treated", "post", "treated_post"]])
        mod = PanelOLS(sub["log_q"], exog, entity_effects=True, time_effects=True)
        results[name] = mod.fit(cov_type="clustered", cluster_entity=True)
    return results


def event_study(panel: pd.DataFrame, exporter: str, scheme_year: int, hs_indicator: str) -> pd.DataFrame:
    """Create event-time dummies for imports from a treated exporter."""
    sub = panel[
        (panel["i"] == exporter) & (panel[hs_indicator] == 1)
    ].copy()
    sub["event_time"] = sub["t"] - scheme_year
    return sub


def heterogeneous_effects(
    panel: pd.DataFrame,
    conn_var: str,
    treated_exporters: List[str],
    scheme_year: int,
) -> Dict[str, Any]:
    """Interact treatment with a connectedness variable for each HS set."""
    results: Dict[str, Any] = {}
    for name in HS_CODE_SETS:
        sub = panel[panel[f"is_{name}"] == 1].copy()
        sub["treated"] = sub["i"].isin(treated_exporters).astype(int)
        sub["post"] = (sub["t"] >= scheme_year).astype(int)
        sub["treated_post"] = sub["treated"] * sub["post"]
        sub["interaction"] = sub["treated_post"] * sub[conn_var]
        sub["pair"] = sub["i"] + "_" + sub["j"]
        sub = sub.set_index(["pair", "t"])
        sub["log_q"] = np.log(sub["q"])
        exog = sm.add_constant(sub[["treated_post", conn_var, "interaction"]])
        mod = PanelOLS(sub["log_q"], exog, entity_effects=True, time_effects=True)
        results[name] = mod.fit(cov_type="clustered", cluster_entity=True)
    return results
