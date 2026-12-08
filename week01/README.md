# Week 1: CSV Hours Summary Tool

A small command-line tool that reads a CSV of daily study hours and prints a summary: total planned hours, total actual hours, the daily average and the best day.

## How to run it

From the repo root:

```
python week01/csv_tool.py week01/hours.csv
```

The CSV needs a header row and three columns:

```
date,planned,actual
2026-11-30,3.5,4
2026-12-01,3.5,0
```

## Example output

```
Planned: 26.50 hrs
Actual: 10.70 hrs
Average: 1.78 hrs/day
Best day: 2026-11-30
```

## What it handles

| Situation                                                 | What happens                                                                     |
| --------------------------------------------------------- | -------------------------------------------------------------------------------- |
| No filename given                                         | Prints a usage line and exits with code 1                                        |
| File does not exist                                       | Prints which file is missing and exits with code 1                               |
| File has only the header                                  | Prints "No data rows found" and exits with code 1                                |
| A bad row (text instead of a number, or a missing column) | Prints a warning with the bad line, skips it, and still summarizes the good rows |

## How it is built

Three functions, each with one job:

- `load_rows(filename)` reads the file and turns each valid line into a dict with float hours
- `summarize(rows)` works out the totals, average and best day, and returns them as a dict
- `report(summary)` prints the summary
