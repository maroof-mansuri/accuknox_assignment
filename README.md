# AccuKnox Assignment  workflow

Python and SQLite solutions for Problem Statement 1.

## Tasks

| File | Task |
|------|------|
| `task1.py` | Fetches a list of books from the Open Library API and stores them in `books.db` |
| `task2.py` | Fetches student scores, calculates the average and draws a bar chart |
| `task3.py` | Reads `users.csv` and inserts the users into `users.db` |
| `task4_complex_code.py` | Most complex Python code: sales analysis with a chart |
| `task5_complex_data.py` | Most complex database code: SQLite tables and advanced queries |

## How to run

1. Install Python 3 and download this repo. 
2. Open a terminal in the inner `accuknox_assignment` folder (the one with `task1.py`).
3. Install the libraries:

```
pip install requests matplotlib
```

4. Run each task:

```
python task1.py
python task2.py
python task3.py
python task4_complex_code.py
python task5_complex_data.py
```

## Notes

- `task1.py` and `task2.py` need an internet connection.
- `task2.py` and `task4_complex_code.py` open a chart window. Close it to finish the script. Charts are also saved as PNG files.
- The data in tasks 4 and 5 is sample data created in the code.
