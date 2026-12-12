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