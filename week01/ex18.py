#Append -> [1.5, 2, 2.5, 2, 1.5, 0, 0.5, 3]
#Insert -> [1.5, 3, 2, 2.5, 2, 1.5, 0, 0.5, 3]
#remove -> [1.5, 3, 2.5, 2, 1.5, 0, 0.5, 3]
#pop -> 1.5
# ValueError when try to remove something thats not in the list - not in list

# a[:] creates a new copy while simple a=b pointsto same list

hours_studied=[1.5,2,2.5,2,1.5,0,0.5]
a=hours_studied[:]

print(a)

a.append(3)  #Add 3 at the laast to list
print(a)

a.insert(1,3) #Insert '3' at index 1
print(a)

a.remove(2) # Removes the first encounter of the value
print(a)

b=a.pop(0)  #Removes the value at the index
print(b)

#print(hours_studied) 

#a.remove(9)
#print(a)

