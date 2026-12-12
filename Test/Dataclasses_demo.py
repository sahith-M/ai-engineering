'''@dataclass reads the field lines and writes __init__ for you. It writes two more things too:

__repr__, so printing the object shows its field values instead of a memory address
__eq__, so two entries with the same hours and minutes count as equal'''



from dataclasses import dataclass

@dataclass
class Time:

    hours: int
    minutes: int

test_time=Time(23,59)  
print(test_time)   #Time(hours=23, minutes=59)

def total_minutes(*args , **kwargs):
    print(args) # its a tuple of input argumrnts
    print(kwargs)
    entries=[]
    for entrie in args:
        b=entrie.split(":")
        if len(b)==2:
                try:
                    if 0<=int(b[0])<=23 and 0<=int(b[1])<=59:
                        entry=Time(int(b[0]),int(b[1]))
                        entries.append(entry)
                except ValueError:
                     continue
                     
    total_sum=sum(x.hours*60 + x.minutes for x in entries)

    print(entries)

    unit=kwargs.get("unit","minutes")
    if unit=="minutes":
        return total_sum
    if unit=="hours":
         return total_sum/60
    raise ValueError(f"Unsupported unit: {unit!r}")

print(total_minutes("23:59", "1:00", unit="hours")) 
