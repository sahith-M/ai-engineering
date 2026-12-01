# a-> [0, 0.5, 1.5, 1.5, 2, 2, 2.5]
#b -> [2.5, 2, 2, 1.5, 1.5, 0.5, 0]
# sort() ->[0, 0.5, 1.5, 1.5, 2, 2, 2.5]


hours_studied=[1.5,2,2.5,2,1.5,0,0.5]

a=sorted(hours_studied)   # The original list remians same -- while it  creates a copy -- sorted works on lists,tuples,dicts and sets
b=sorted( hours_studied, reverse=True) # list in descending order

print(a)
print(b)

c=hours_studied.sort() #List only --- changes the originsl list
print(hours_studied)

#print(c) -> returns none

#print(sorted(hours_studied[:3], reverse=True))

print(sorted(hours_studied, reverse=True)[:3])