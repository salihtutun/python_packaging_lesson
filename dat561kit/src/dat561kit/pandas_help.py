"""Helper functions from Labs 9-13 — designed to be used with pandas
`.apply()`, `.groupby()` and `.transform()`."""

import pandas as pd

JAPANESE_BRANDS = ["honda", "mazda", "toyota", "nissan", "datsun"]


def japanese_car(car_name):
    """True if the car name contains a Japanese brand (Lab 11/12, mtcars).

    >>> japanese_car("Mazda RX4")
    True
    >>> japanese_car("Ferrari Dino")
    False
    """
    name = car_name.lower()
    return any(brand in name for brand in JAPANESE_BRANDS)


def temp_category(temp):
    """'high' if temp > 80, 'low' if temp < 65, otherwise 'middle' (Lab 13, NFL).

    >>> [temp_category(t) for t in (90, 70, 50)]
    ['high', 'middle', 'low']
    """
    if temp > 80:
        return "high"
    if temp < 65:
        return "low"
    return "middle"


def survivor(row):
    """1 if the passenger is a child (< 15) or female, else 0 (Lab 10, Titanic).

    Use with:  df.apply(survivor, axis=1)
    Expects columns "Age" and "Gender". Missing age -> 0.
    """
    age = row["Age"]
    if pd.isna(age):
        return 0
    return int(age < 15 or row["Gender"] == "female")


def burrito_or_bowl(item):
    """Classify a Chipotle item as 'Burrito', 'Bowl' or 'Other' (Lab 9).

    >>> burrito_or_bowl("Chicken Burrito"), burrito_or_bowl("Steak Bowl")
    ('Burrito', 'Bowl')
    """
    item = item.lower()
    if "burrito" in item:
        return "Burrito"
    if "bowl" in item:
        return "Bowl"
    return "Other"


def standardize_by_group(df, group_col, value_col):
    """Return z-scores of `value_col` computed within each group (Lab 13).

    Same as:
        df.groupby(group_col)[value_col].transform(lambda x: (x - x.mean()) / x.std())
    """
    return df.groupby(group_col)[value_col].transform(lambda x: (x - x.mean()) / x.std())
