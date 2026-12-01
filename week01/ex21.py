shift_time=("22:00", "08:00")

print(type(shift_time))

start,end=shift_time  # Unpacking in tuple

#shift_time[0]="23:00" #TypeError: 'tuple' object does not support item assignment

print(f"Shift time starts at {start} and ends at {end}")

#Tuples are safe from making changes -> immutable