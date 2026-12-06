with open("words.txt","r", encoding="utf-8") as file:
    sentence=file.read()

def word_count(sentence):
    words=sentence.split()
    counts={}

    words=[x.lower() for x in words]

    for x in words:
        if counts.get(x,0):
            counts[x]+=1
        else:
            counts[x]=1
    return counts



print(word_count(sentence))