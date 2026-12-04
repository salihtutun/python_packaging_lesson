import numpy as np
import pandas as pd

from dat561kit import (
    burrito_or_bowl,
    japanese_car,
    load_mtcars,
    standardize_by_group,
    survivor,
    temp_category,
)


def test_japanese_car():
    assert japanese_car("Toyota Corolla")
    assert japanese_car("HONDA civic")
    assert not japanese_car("Tesla Model 3")


def test_temp_category_boundaries():
    assert temp_category(80) == "middle"
    assert temp_category(65) == "middle"
    assert temp_category(81) == "high"
    assert temp_category(64) == "low"


def test_survivor():
    df = pd.DataFrame({"Age": [10, 40, 40, np.nan], "Gender": ["male", "female", "male", "female"]})
    assert df.apply(survivor, axis=1).tolist() == [1, 1, 0, 0]


def test_burrito_or_bowl():
    assert burrito_or_bowl("Chips and Fresh Tomato Salsa") == "Other"


def test_standardize_by_group():
    df = pd.DataFrame({"g": ["a", "a", "b", "b"], "v": [1.0, 3.0, 10.0, 20.0]})
    z = standardize_by_group(df, "g", "v")
    assert np.allclose(z.groupby(df["g"]).mean(), 0)


def test_load_mtcars():
    df = load_mtcars()
    assert df.shape == (32, 12)
    assert df["car_name"].apply(japanese_car).sum() == 6
