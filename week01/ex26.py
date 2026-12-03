#count -> 5
#topics -> {'dicts', 'lists', 'sets', 'comprehensions', 'tuples'}



exercises = [
    {"name": "ex16", "topic": "lists", "done": True},
    {"name": "ex17", "topic": "lists", "done": True},
    {"name": "ex21", "topic": "tuples", "done": True},
    {"name": "ex22", "topic": "sets",},
    {"name": "ex24", "topic": "dicts", "done": True},
    {"name": "ex26", "topic": "dicts", "done": False},
    {"name": "ex27", "topic": "comprehensions", "done": False},
]
count=0
topics=set()
for x in exercises:
    if x.get('done', False):                      # here when data is missing .get(key, default) helps in finiding missing data
        #print(f" {x["name"]} is done")
        count+=1   
    else:
        print(f"{x['name']} is not done")   
    #print(f"{x['topic']}")
    #topics.append(x['topic'])
    topics.add(x['topic'])
print(f"Number of exercises done : {count}")
print(topics)