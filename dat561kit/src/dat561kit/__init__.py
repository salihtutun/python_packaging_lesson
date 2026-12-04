"""dat561kit — reusable functions from the DAT 561 labs.

Modules
-------
basics      : Labs 1-7  (loops, conditionals, lists, dictionaries)
simulation  : Lab 8     (Monte Carlo with NumPy)
pandas_help : Labs 9-13 (apply, lambda, groupby, transform)
datasets    : sample data shipped inside the package

Thanks to the imports below, users can write
    from dat561kit import centered_average
instead of
    from dat561kit.basics import centered_average
"""

from .basics import centered_average, count_stop_words, has22, is_prime
from .datasets import load_mtcars
from .pandas_help import (
    burrito_or_bowl,
    japanese_car,
    standardize_by_group,
    survivor,
    temp_category,
)
from .simulation import estimate_pi, monte_carlo, roll_dice

__version__ = "0.1.0"

__all__ = [
    "is_prime",
    "centered_average",
    "has22",
    "count_stop_words",
    "estimate_pi",
    "roll_dice",
    "monte_carlo",
    "japanese_car",
    "temp_category",
    "survivor",
    "burrito_or_bowl",
    "standardize_by_group",
    "load_mtcars",
]
