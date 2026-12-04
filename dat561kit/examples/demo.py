"""Run after `pip install -e .`  ->  python examples/demo.py"""

import dat561kit as dk

print("dat561kit version:", dk.__version__)
print("Primes below 30:", [x for x in range(30) if dk.is_prime(x)])
print("Centered average:", dk.centered_average([1, 1, 5, 5, 10, 8, 7]))
print("Pi estimate:", dk.estimate_pi(100_000, seed=0))

df = dk.load_mtcars()
df["japanese"] = df["car_name"].apply(dk.japanese_car)
print(df.groupby("japanese")["mpg"].mean().round(2))
