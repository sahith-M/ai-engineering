

def first_unique(s):
    a=[x.lower() for x in s]
    b={}
    for t in a:
        if t in b:
            b[t]+=1
        else:
            b[t]=1
    for x in b:
        if b[x]==1:
            return x
        
    return None

s=first_unique("swiss")
print(s)



