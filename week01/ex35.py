class Exercise:

    def __init__(self, name,topic,done):
        self.name=name
        self.topic=topic
        self.done=done
    def summary(self):
        if self.done:
            return f"{self.name} ({self.topic}) is done"
        else:
            return f"{self.name} ({self.topic}) is pending"
            

class TimedExercise(Exercise):
    def __init__(self,name,topic,done, minutes):
        super().__init__(name,topic,done)
        self.minutes=minutes
    def summary(self):
        return f"{super().summary()} , {self.minutes}min"
    
    


ex_3=TimedExercise("ex35","Inheritance",False,30)
print(ex_3.summary())



