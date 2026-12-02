# Model Building in Mathematical Programming — GAMSPy

GAMSPy translations of the exercises in H. Paul Williams, Model Building in
Mathematical Programming, written as Jupyter notebooks.

The book itself is not part of this repository.

## Source

H. Paul Williams, *Model Building in Mathematical Programming*, 5th edition,
Wiley, 2013. ISBN 978-1-118-44333-0.
[Publisher's page](https://www.wiley.com/en-us/Model+Building+in+Mathematical+Programming%2C+5th+Edition-p-9781118443330).

The notebooks follow the exercises of Chapter 12 ("The Problems"), numbered as in
the book (e.g. `01_food_manufacture_1.ipynb` is exercise 12.1). See the book for the
original problem statements, formulations (Chapter 13) and discussion of the solutions (Chapter 14).

## Setup

```sh
uv sync
```

## Usage

```sh
uv run jupyter lab  # open the notebooks
uv run pytest       # execute every notebook
uv run ruff check   # lint
uv run ty check     # type check
```

Notebooks live in `notebooks/`.
