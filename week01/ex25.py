sentence="the cat sat on the mat the end"

words=sentence.split()
print(words)

help={}

for x in words:
    if x in help:
        help[x]+=1
    else:
        help[x]=1
       
print(help)

    
    