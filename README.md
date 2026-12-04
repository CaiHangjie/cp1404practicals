# CP1404 Practicals

I am studying Programming II at JCU Singapore. This repository contains my
weekly Python practicals for CP1404.

## What I have learned about clean code

- Use names that explain the code. In `guitar.py`, `VINTAGE_AGE` tells me what 50 means without needing a comment.
- Give each function one job. In `project_management.py`, `load_projects()` reads the data and `display_projects()` shows it. I can change how the list looks without changing how the file is read.
- Test both sides of a boundary. A 49-year-old guitar should return `False` from `is_vintage()`, and a 50-year-old guitar should return `True`. These two cases catch the difference between `>` and `>=`.

## Course resources

- [Programming Patterns](https://github.com/CP1404/Starter/wiki/Programming-Patterns)
- [CP1404 Practicals](https://github.com/CP1404/Practicals)