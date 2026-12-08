

#FileNotFoundError:No such file or directory: 'missing.txt'  - if there's no file


try:

    with open("missing.txt","r",encoding="utf-8") as file:         
        content=file.read()
        print(content)
except FileNotFoundError as e:
    print(f"{e}")


with open("hours.txt", "r", encoding="utf-8") as file:

    for line in file:
        a=line.strip()
        a=a.split(",")
        try:
            print(int(a[1]))
        except (IndexError, ValueError) as e:   #Tuple to catch more than one error - except  while simple except hids the exact bugs or error
            print(f"Bad line {line} - {e}")
    

    
    