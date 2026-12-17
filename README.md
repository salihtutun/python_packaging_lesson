# DAT 561 Lab — Build Your Own Python Package

Hands-on lab: turn course functions into an installable package (`pip`-ready).

## What

| Path | Role |
|---|---|
| [`Lab_Build_Your_Own_Package.ipynb`](Lab_Build_Your_Own_Package.ipynb) | **Start here** — build `mylabkit` step by step |
| [`slides/python_packaging.pdf`](slides/python_packaging.pdf) | Lecture slides |
| [`dat561kit/`](dat561kit/) | Finished example package (Labs 1–13 helpers) |

You learn: module vs package, `pyproject.toml`, editable installs, `pytest`, and `python -m build`.

## Why

Data-science students write useful functions in notebooks but rarely ship them. Packaging is the bridge from “works on my machine” to something classmates (or future you) can `import` reliably.

## How to run

```bash
git clone https://github.com/salihtutun/python_packaging_lesson.git
cd python_packaging_lesson
```

Or download ZIP from the green **Code** button.

1. Open **Anaconda Navigator → Jupyter** and open `Lab_Build_Your_Own_Package.ipynb` **in this folder** (next to `dat561kit/`).
2. Run cells top to bottom (notebook installs `build` / `pytest` as needed).

**Python:** 3.9+ with `pandas`, `numpy`, `matplotlib` (Anaconda is fine).

### Install the finished example from GitHub

```bash
pip install "git+https://github.com/salihtutun/python_packaging_lesson.git#subdirectory=dat561kit"
```

```python
import dat561kit as dk
dk.is_prime(97)
dk.estimate_pi(100_000, seed=0)
```

Uninstall: `pip uninstall dat561kit`.

---

> Maintained by [Salih Tutun, PhD](https://github.com/salihtutun) · [Cobsmind](https://cobsmind.com/en/) · [WashU Olin](https://olin.wustl.edu)
