a=["24:00", "10:60", "09:5x"]

b=[]
d=[]
for x in a:
    c=x.split(":")
    try:

        if int(c[0])<=23:
            b.append(int(c[0]))

            if int(c[1])<=59:
                d.append(int(c[1]))

    except ValueError:
        pass

print(b)
print(d)

count=len(a)-len(b)

s=sum(x*60 for x in b)
min_sum=sum(x for x in d)
total=s+min_sum

answer=(total,count)
print(answer)


