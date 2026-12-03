# a[key] is how usually get the value -> if there's any missing key .get() returns None or any default message but can't be used all the time

day_block = {"Mon": "00:00 - 3:00" , "Tue": "00:00-3:00", "Wed": "18:00-20:30", "Thu": "16:00 - 20:00", "Fri": "16:00 - 20:00"}

print(day_block["Thu"])
#print(day_block["Sun"]) #Key Error

print(day_block.get("Sun")) # None withhout error
print(day_block.get("Sun","No block today"))

day_block["Sat"]="00:00 - 3:00"
print(day_block)
day_block["Mon"]="23:00 - 3:00"
print(day_block)
del day_block["Fri"]
print(day_block)
x=day_block.pop("Sun", None)
print(x)