# Build Your Own Python Package 📦

**DAT 561: Introduction to Python and Data Science, lab session**

Learn how to turn the functions from our labs into a real Python package that anyone can install with `pip`.

| File / folder | What it is |
|---|---|
| [`Lab_Build_Your_Own_Package.ipynb`](Lab_Build_Your_Own_Package.ipynb) | **Start here.** The lab notebook. You build the package `mylabkit` step by step |
| [`slides/python_packaging.pdf`](slides/python_packaging.pdf) | The lecture slides (LaTeX source: [`python_packaging.tex`](slides/python_packaging.tex)) |
| [`dat561kit/`](dat561kit/) | The finished example package, with functions from Labs 1–13 |

---

## 1. Get the materials

**Option A: download (no Git needed)**
1. Click the green **`<> Code`** button above, then **Download ZIP**,
   or use this link: <https://github.com/salihtutun/python_packaging_lesson/archive/refs/heads/main.zip>
2. Unzip the folder.

**Option B: with Git**
```bash
git clone https://github.com/salihtutun/python_packaging_lesson.git
cd python_packaging_lesson
```

## 2. Run the lab

1. Open **Anaconda Navigator → Jupyter Notebook** (or JupyterLab).
2. Go to the `python_packaging_lesson` folder and open `Lab_Build_Your_Own_Package.ipynb`.
3. Run the cells from top to bottom. The notebook installs everything it needs (`build`, `pytest`).

> Keep the notebook in the same folder as `dat561kit/`. The notebook uses that folder.

## 3. Install the finished package directly from GitHub

You can install `dat561kit` without downloading anything:

```bash
pip install "git+https://github.com/salihtutun/python_packaging_lesson.git#subdirectory=dat561kit"
```

In a Jupyter notebook, use `%pip install ...` instead, then restart the kernel. Then:

```python
import dat561kit as dk

dk.is_prime(97)                          # Lab 1   -> True
dk.centered_average([1, 1, 5, 5, 10, 8, 7])  # Lab 5   -> 5.2
dk.estimate_pi(100_000, seed=0)          # Lab 8   -> about 3.14

cars = dk.load_mtcars()                  # data ships inside the package
cars["japanese"] = cars["car_name"].apply(dk.japanese_car)   # Lab 11
cars.groupby("japanese")["mpg"].mean()
```

To remove it: `pip uninstall dat561kit`

## What you will learn

1. **Module** = one `.py` file. **Package** = a folder of modules with `__init__.py`.
2. `pyproject.toml` describes the package: name, version, dependencies.
3. `pip install -e .` installs it so you can `import` it from anywhere.
4. `pytest` runs tests that prove the code works.
5. `python -m build` creates a wheel (`.whl`) you can share by file, GitHub, or PyPI.

## Requirements

Python 3.9+ with `pandas`, `numpy`, `matplotlib` and Jupyter. Anaconda includes all of them.

---

> Maintained by [Salih Tutun, PhD](https://github.com/salihtutun) · [Cobsmind](https://cobsmind.com/en/) · [WashU Olin](https://olin.wustl.edu)

