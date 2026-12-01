a=["python", "sql", "git", "python", "fastapi", "sql", "git"]

a.append("Python")

for x in range(len(a)):
    a[x]=a[x].lower()

length=len(set(a)) #4
print(length)
#b=list(set(a))
#c=b.sort()
print(sorted(set(a))) #['fastapi', 'git', 'python', 'sql']