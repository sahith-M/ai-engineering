# Under the target -> verdict(4,target=6)
# On the target -> verdict(4.5)
#Under the target -> verdict(2)

def verdict(average,target=30/7):

    if  target-0.5 <= average <= target+0.5:
        return "On the target"
    elif average< target:
        return "Under the target"
    else:
        return "Over the daily target"
#target_reached=verdict(5)

target_reached=verdict(4,target=6)
print(target_reached)
print(verdict(30/7 + 0.5))

# Prints displays the output on the terminal while returns sends the value to function caller -- stores it or reuses it