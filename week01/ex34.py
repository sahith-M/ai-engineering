class Exercise:

    def __init__(self, name,topic,done):
        self.name=name
        self.topic=topic
        self.done=done
    def summary(self):
        if self.done:
            return f"{self.name} ({self.topic}) is done"
        else:
            return f"{self.name} ({self.topic}) is not done"
            

ex_1=Exercise("ex32","Files",True)
ex_2=Exercise("ex34","OOPS",False)

print(ex_1.topic)
print(ex_2.summary())