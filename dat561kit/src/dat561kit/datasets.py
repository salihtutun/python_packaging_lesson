"""Sample datasets that ship INSIDE the package.

Because the CSV is part of the package, it works no matter which folder
the user is in — no more "FileNotFoundError: data/mtcars.csv"!
"""

from importlib import resources

import pandas as pd


def load_mtcars():
    """Return the mtcars dataset (used in Labs 10-12) as a DataFrame."""
    csv_file = resources.files("dat561kit") / "data" / "mtcars.csv"
    with csv_file.open("r", encoding="utf-8") as fh:
        return pd.read_csv(fh)
