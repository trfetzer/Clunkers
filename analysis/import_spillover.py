"""Import-side spillover analysis for used vehicle flows.

This module outlines code to study whether scrappage schemes in
origin countries lead to increased imports of used vehicles in
other destinations, potentially mediated by country connectedness.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

import pandas as pd


@dataclass
class ConnectednessVariables:
    """Container for dyadic connectedness measures."""

    gps_euc_dist_ij: str = "gps_euc_dist_ij"
    contig: str = "contig"
    colony: str = "colony"
    scaled_sci: str = "scaled_sci"


def load_connectedness(path: str) -> pd.DataFrame:
    """Load dyadic country connectedness measures."""
    return pd.read_csv(path)


def prepare_import_panel(
    baci: pd.DataFrame,
    hs_codes: Iterable[str],
    connectedness: pd.DataFrame,
) -> pd.DataFrame:
    """Merge BACI imports with connectedness metrics."""
    df = baci[baci["k"].isin(hs_codes)].copy()
    df = df.merge(
        connectedness,
        left_on=["i", "j"],
        right_on=["exporter", "importer"],
        how="left",
    )
    return df


def difference_in_differences(panel: pd.DataFrame, schemes: List[int]) -> None:
    """Set up a DiD model comparing treated vs. control importers."""
    # Regression code would go here.
    pass


def event_study(panel: pd.DataFrame, scheme_year: int) -> pd.DataFrame:
    """Create event-time dummies for an importing country."""
    panel = panel.copy()
    panel["event_time"] = panel["t"] - scheme_year
    return panel


def heterogeneous_effects(panel: pd.DataFrame, conn_var: str) -> None:
    """Placeholder for interacting treatment with a connectedness variable."""
    # Regression code would go here.
    pass

