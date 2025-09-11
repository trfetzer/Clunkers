# Clunkers

This repository explores international "cash for clunkers" programs and sets up code templates for analyzing the trade and environmental impacts of these scrappage schemes.

## Structure

- `data/raw/` – placeholder for raw datasets. Includes a U.S. state-level CARS program summary.
- `data/processed/` – cleaned or manually compiled datasets.
- `analysis/` – Python modules outlining econometric approaches for export leakage, import spillovers, and downstream petroleum impacts. The code defines narrow, core and broad HS code sets to flexibly identify used-vehicle flows.

## Data

The file `data/processed/scrappage_summary.csv` provides a cross-country summary of scrappage programs in the late 2000s.

The raw file `data/raw/us_state_freq.csv` lists the number of vehicles traded under the U.S. 2009 CARS program by state.

## Tasks

1. **Scheme inventory** – tabulate scrappage schemes and narrative leakage evidence.
2. **Export leakage analysis** – panel/event-study setup using BACI trade data and multiple HS code definitions.
3. **Import spillover analysis** – panel/event-study setup with dyadic connectedness controls and HS code group comparisons.
4. **Petroleum demand link** – connect used-vehicle exports to refined petroleum imports.
