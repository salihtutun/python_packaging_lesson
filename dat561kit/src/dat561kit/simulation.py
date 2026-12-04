"""Monte Carlo simulation functions from Lab 8 (NumPy)."""

import numpy as np


def estimate_pi(n, seed=None):
    """Estimate pi by throwing n random points into a 2x2 square (Lab 8).

    The fraction of points inside the unit circle is about pi/4.
    Use `seed` to get the same answer every time.
    """
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    y = rng.uniform(-1, 1, n)
    inside = (x ** 2 + y ** 2) <= 1      # vectorized version of Check_Circle
    return float(4 * inside.mean())


def roll_dice(rng=None):
    """Roll three 6-sided dice; return 1 if the max roll is > 3, else 0 (Lab 8)."""
    if rng is None:
        rng = np.random.default_rng()
    return int(rng.integers(1, 7, 3).max() > 3)


def monte_carlo(trial, n, seed=None):
    """Run `trial(rng)` n times; return (mean, 95% confidence-interval half-width).

    `trial` is any function that takes a random generator and returns a number.

    >>> mean, ci = monte_carlo(roll_dice, 10_000, seed=1)
    >>> round(mean, 1)        # exact answer is 1 - (3/6)**3 = 0.875
    0.9
    """
    rng = np.random.default_rng(seed)
    results = np.array([trial(rng) for _ in range(n)])
    ci_width = 1.96 * results.std() / np.sqrt(n)
    return float(results.mean()), float(ci_width)
