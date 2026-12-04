'''
Each line read from the file already ends with \n.
print() adds its own \n at the end.
So you get two newlines in a row, which shows up as a blank line.
'''

# strip() helps in removing the extra blank space

with open("hours.txt","a", encoding="utf-8") as file:

    file.write("This is the end of file\n")

with open("hours.txt", "r", encoding="utf-8") as file:

    #content=file.read()
    for line in file:
        print(line.strip())

