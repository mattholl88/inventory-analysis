# Inventory Analysis Utility

A small Python command-line tool that reads `inventory_data.csv` and lists products
whose stock level is below their reorder threshold.

## Requirements
- Python 3.8 or newer
- No third-party packages are required

## Run
Open a terminal in this folder and run:

```bash
python inventory_analyzer.py
```

On some Windows installations, use:

```bash
py inventory_analyzer.py
```

## Data handling
- The value `Out of Stock` is interpreted as a stock level of `0`.
- Rows with missing or invalid required values are reported as data-quality warnings
  and are not used in the reorder comparison.
- The supplied P1009 row did not include a reorder threshold. Its threshold is left
  blank rather than guessed, so the program reports that row as a warning.

## Expected reorder results for the supplied data
- P1001 — Electronics
- P1002 — Electronics
- P1003 — Home
- P1005 — Electronics
- P1006 — Home
- P1007 — Apparel
- P1010 — Apparel

## Git workflow reminder
The assignment requires the initial data import commit on `main`, then development
on `feature-inventory-logic`. Keep the feature branch after merging the pull request.
