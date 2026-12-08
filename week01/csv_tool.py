# rows[0] = {"date":  , "planned:" , "actual:"}
'''
Planned: 26.5 hrs
Actual: 10.7 hrs
Average: 1.78 hrs/day
Best day: 2026-11-30
'''

import sys
def load_rows(filename):
    try:
        with open(filename,"r",encoding="utf-8") as file:
            a=[]
            for line in file:
                line=line.strip()

                line=line.split(",")
                a.append(line)
    except FileNotFoundError:
        print(f"The file {filename} is missing")
        sys.exit(1)

    rows=[]
    for i in range(1,len(a)):
        try:
            r={}
            r["date"]=a[i][0]
            r["planned"]=float(a[i][1])
            r["actual"]=float(a[i][2])
            rows.append(r)
        except (IndexError, ValueError) as e:
            print(f"Bad line {a[i]} - {e}")

    return rows

try:
    filename=sys.argv[1]
except IndexError:
    print("Usage: python csv_tool.py <file.csv>")
    sys.exit(1)

rows = load_rows(filename)
if not rows:
    print("No data rows found in hours.csv")
    sys.exit(1)

def summarize(rows):
    summary={}
    summary['planned']=sum(read['planned'] for read in rows)
    summary['actual']=sum(read.get('actual',0) for read in rows)
    summary['average']=sum(read.get('actual',0) for read in rows)/len(rows)
    x=max(rows, key=lambda r:r["actual"])
    summary['best_day']=x['date']
    return summary

def report(summary):
    print(f"Planned: {summary['planned']:.2f} hrs")
    print(f"Actual: {summary['actual']:.2f} hrs")
    print(f"Average: {summary['average']:.2f} hrs/day")
    print(f"Best day: {summary['best_day']}")

summary = summarize(rows)
report(summary)