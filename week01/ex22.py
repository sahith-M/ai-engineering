# union -> {'Fri', 'Wed', 'Sat', 'Mon', 'Thurs'}
# Intersection -> {'Fri'}
#Difference ->{'Wed', 'Thurs'}
# ^ -> {'Mon', 'Sat', 'Wed', 'Thurs'}

#Sets are unordered , unindexed - mutable

days_studied={"Wed","Thurs","Fri"}
shift_days={"Fri","Sat","Mon"}

print(days_studied | shift_days)
print(days_studied & shift_days)
print(days_studied-shift_days)
print(days_studied^shift_days)