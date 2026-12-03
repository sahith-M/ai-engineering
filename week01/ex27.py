#squares -> [1,4,9,16,25,36,49,64,81,100]
#even_squares -> [4, 16, 36, 64, 100]

#num=[1,2,3,4,5,6,7,8,9,10]

num=[n for n in range(1,11)]    

squares=[n**2 for n in num]    # oer  -> sq=[n**2 for n in range(1,11)]
even_squares=[n**2 for n in num if n%2==0 ]
print(squares)
print(even_squares)

a=["python", "sql", "git", "Python", "fastapi", "sql", "git"]

new_a=[x.lower() for x in a]  # a remians the same cause comprehension creates new list and maintains the original intact

'''The when is this useful : keep the raw data untouched so you can re-clean it differently later, or compare before and after. That's the same before/after idea your eval reports will use.'''
print(new_a)