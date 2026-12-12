from hours_tool.reader import load_rows

from hours_tool.summary import summarize

from hours_tool.report import report

import sys


try:
    filename=sys.argv[1]
except IndexError:
    print("Usage: python csv_tool.py <file.csv>")
    sys.exit(1)

rows = load_rows(filename)
if not rows:
    print("No data rows found in hours.csv")
    sys.exit(1)





summary = summarize(rows)
report(summary)