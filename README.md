# Data engineering interview practice

A single-page practice site for data engineering interviews: SQL problems run on DuckDB-WASM, Python and pandas problems run on Pyodide, plus pipeline design prompts and a knowledge quiz. Everything runs in the browser; progress is stored in localStorage (use the backup button on the Progress tab).

## Editing problems

Problems live in `src/` (`problems_sql.py`, `problems_py.py`, `problems_design.py`, `quiz.py`). After editing:

```bash
cd src
pip install duckdb pandas
python3 test_problems.py   # checks every reference solution
python3 build.py           # rebuilds ../index.html
```
