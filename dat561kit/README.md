# dat561kit

Reusable functions from the DAT 561 labs, bundled as an installable Python package.

| Module | From | Functions |
|---|---|---|
| `basics` | Labs 1–7 | `is_prime`, `centered_average`, `has22`, `count_stop_words` |
| `simulation` | Lab 8 | `estimate_pi`, `roll_dice`, `monte_carlo` |
| `pandas_help` | Labs 9–13 | `japanese_car`, `temp_category`, `survivor`, `burrito_or_bowl`, `standardize_by_group` |
| `datasets` | Labs 10–12 | `load_mtcars` |

## Install

From this folder (editable mode, for development):

```bash
pip install -e .
```

From a built wheel:

```bash
pip install dist/dat561kit-0.1.0-py3-none-any.whl
```

## Use

```python
import dat561kit as dk

dk.is_prime(97)                       # True
dk.centered_average([1, 2, 3, 4, 100])  # 3.0
dk.estimate_pi(100_000, seed=0)       # ~3.14

df = dk.load_mtcars()
df["japanese"] = df["car_name"].apply(dk.japanese_car)
df.groupby("japanese")["mpg"].mean()
```

## Test

```bash
pip install pytest
pytest
```
