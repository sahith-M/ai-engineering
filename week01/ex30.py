'''
{'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}
{'python': 2, 'is': 2, 'fun': 1, 'and': 1, 'everywhere': 1}
{'the': 2, 'end.': 1, 'end': 1}
{}
{}
{'git': 1, 'push': 1, 'commit': 1}
'''


def counts(sentence):
    a=sentence.split()
    a=[x.lower() for x in a]
    b={}
   
    #print(a)
    for x in a:
            if x in b:
                b[x]+=1
            else:
                b[x]=1  
    return b

message=counts("the Cat sat on the mat")
print(message.get("the"))
print(message.get("dog",0))
message=counts("Python is fun and python is everywhere")
print(message)
message=counts("the end. The END")
print(message)
message=counts("")
print(message)
message=counts("  ")
print(message)
message=counts("git   push    commit")
print(message)