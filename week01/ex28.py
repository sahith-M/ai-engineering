#not_done -> {'sets', 'dicts', 'comprehensions'}
#Exercises not done -> ['ex22', 'ex26', 'ex27']
#week -> ['Mon', 'Wed']
#Sum -> 7

exercises = [
    {"name": "ex16", "topic": "lists", "done": True},
    {"name": "ex17", "topic": "lists", "done": True},
    {"name": "ex21", "topic": "tuples", "done": True},
    {"name": "ex22", "topic": "sets",},
    {"name": "ex24", "topic": "dicts", "done": True},
    {"name": "ex26", "topic": "dicts", "done": False},
    {"name": "ex27", "topic": "comprehensions", "done": False},
]

not_done={x['topic'] for x in exercises if  not x.get('done',False)}
not_done_ex=[x['name'] for x in exercises if  not x.get('done',False)]

print(not_done)
print(not_done_ex)

week = [
    {"day": "Mon", "hours": 4},
    {"day": "Tue", "hours": 1},
    {"day": "Wed", "hours": 2},
    {"day": "Thu", "hours": 0},
    {"day": "Fri", "hours": 0},
    {"day": "Sat", "hours": 0},
    {"day": "Sun", "hours": 0},
]

good_days=[x['day'] for x in week if x['hours']>=2]
print(good_days)

total_hours=sum(x['hours'] for x in week)
print(total_hours)