# UCS751: Modeling and Simulation — Assignment 2

- **Course:** Modeling and Simulation (UCS751)
- **Assignment number:** 2
- **Student name:** Bhawesh War
- **Roll number:** 102313065

## Description

Complete solutions to Assignment 2 of UCS751: written derivations and hand calculations, plus Python 3 programs that implement the algorithms and reproduce every numerical result. Topics: periodic review inventory simulation, Chi-square and runs up-and-down tests, Box–Muller, Poisson, Weibull and Erlang generation, Moore machine and Petri net properties, Nagel–Schreckenberg traffic automaton, batch-means confidence intervals, antithetic variates, verification and validation.

## Folder contents

| File | Purpose |
|---|---|
| `Assignment-2-Solutions.pdf` | Complete written solutions for submission |
| `requirements.txt` | Dependencies (none beyond the Python standard library) |
| `src/question1.py` … `src/question5.py` | One program per question |

Question parts that are purely theoretical are answered in the solutions document only; the program for such a question covers its numerical parts.

## Python version and dependencies

Python 3.8 or newer (written and run with Python 3.12). Only the standard library (`math`, `random`, `collections`) is used, so no `pip install` is needed.

## Running the programs

Run from the repository root:

```bash
python3 src/question1.py
python3 src/question2.py
python3 src/question3.py
python3 src/question4.py
python3 src/question5.py
```

Each program prints labelled results. Random experiments use fixed seeds, so the output is reproducible.
