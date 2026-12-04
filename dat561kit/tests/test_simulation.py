import math

from dat561kit import estimate_pi, monte_carlo, roll_dice


def test_estimate_pi_is_close():
    assert abs(estimate_pi(200_000, seed=0) - math.pi) < 0.02


def test_estimate_pi_seed_is_reproducible():
    assert estimate_pi(1000, seed=42) == estimate_pi(1000, seed=42)


def test_monte_carlo_dice():
    mean, ci = monte_carlo(roll_dice, 20_000, seed=0)
    assert abs(mean - 0.875) < 0.01      # exact: 1 - (1/2)**3
    assert ci > 0
