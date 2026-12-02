# Model Building in Mathematical Programming — GAMSPy

GAMSPy translations of the exercises in H. Paul Williams, *Model Building in
Mathematical Programming*, written as Jupyter notebooks.

The book itself is not part of this repository.

## Setup

```sh
uv sync
```

## Usage

```sh
uv run jupyter lab  # open the notebooks
uv run pytest       # run the tests and execute every notebook
uv run ruff check   # lint
uv run ty check     # type check
```

Notebooks live in `notebooks/`.
