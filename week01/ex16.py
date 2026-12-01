# total   ->10
# max     ->2.5
# min     ->0
# average ->1.43


#hours_studied=[]
target=30/7



hours_studied=[1.5,2,2,2.5,1.5,0,0.5]
total=sum(hours_studied)
print(f"Total hours studied : {total}")


if len(hours_studied)>0:
    print(f"Max : {max(hours_studied)}")
    print(f"Min : {min(hours_studied)}")
    average=total/len(hours_studied)
    print(f"Average: {average:.2f}")
    if  target-0.5<= average<= target+0.5:
        print("On the target")
    elif average< target:
        print("Under the target")
    else:
        print("Over the daily target")
else:
    print("Need atleast one valid entry")