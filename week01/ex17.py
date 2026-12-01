# first day                 ->1.5
# last day                  ->0.5
# day 3 (the human "3rd")   ->2
# first 3 days              ->[1.5,2,2]
# last 3 days               ->[1.5, 0, 0.5]
# every other day           ->[1.5, 2, 1.5, 0.5]
# the whole week reversed   ->[0.5, 0, 1.5, 2.5, 2, 2, 1.5]
# hours_studied[7]          -> List index out of range
# hours_studied[5:20]       ->[0, 0.5]

#Slicing does not return error cause it trims the extra to fit the list while index return need a value

hours_studied=[1.5,2,2,2.5,1.5,0,0.5]

print(hours_studied[0])
print(hours_studied[-1])
print(hours_studied[2])
print(hours_studied[0:3])
print(hours_studied[::2])
print(hours_studied[5:20])
print(hours_studied[-3:])
print(hours_studied[::-1])
#print(hours_studied[7])
