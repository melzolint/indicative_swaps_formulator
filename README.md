# indicative_swaps_formulator

Python 3.11 / PyCharm project scaffold for formulating indicative swaps.
No pricing formula, sign convention, instrument mapping, or output format is assumed yet.

## Setup (Windows PowerShell)

Open the extracted folder in PyCharm. Create/select a Python 3.11 virtual environment in `.venv`.
From the project root run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name indicative_swaps_formulator --display-name "Python (indicative_swaps_formulator)"
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m pytest -q
```

If reusing an existing PyCharm-created `.venv`, skip the first command.
Open `notebooks/00_test_environment.ipynb` and select the registered kernel.
Alternatively run `.\.venv\Scripts\python.exe -m jupyterlab` from the project root.

## Workflow

1. `00_test_environment.ipynb` — verify interpreter, dependencies and project paths.
2. `01_test_data_loading.ipynb` — inspect inputs, schema, data types and mappings.
3. `02_test_swap_formulation.ipynb` — agree and test business rules and calculation examples.
4. `03_test_integration.ipynb` — validate the end-to-end calculation and export workflow.

Develop and test in notebooks, then transfer reusable functions to `src/` and add automated tests in `tests/`. `main.py` will become the production entry point. Do not copy production data into version control. The listed dependencies are preliminary and unpinned; pin the actual environment after validation.

## Data layout

- `data/input/`: raw rate or swap source files.
- `data/reference/`: instrument mappings and other reference data, if required.
- `data/output/`: calculated results.
- `config/`: future non-secret configuration.
- `logs/`: future runtime logs.
