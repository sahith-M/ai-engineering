# ["23:59", "24:00", "12:60", "" and "7"] -> ignore 24,60 and raise error List index out of range error?


def total_minutes(*args):
    print(args) # its a tuple of input argumrnts
    a=[]
    c=[]
   
    for x in args:
        b=x.split(":")
        if len(b)==2:
                try:
                    if 0<=int(b[0])<=23 and 0<=int(b[1])<=59:
                        a.append(int(b[0]))
                        c.append(int(b[1]))
                except ValueError:
                     continue
                     
    total_sum=sum(x*60 for x in a) + sum(c)
    return total_sum

times=["23:59", "24:00", "12:60", "7", "","1:2:3","-01:30","ad:cd"]
print(total_minutes(*times))