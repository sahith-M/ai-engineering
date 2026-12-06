'''An abstract class can't be created itself.
 It forces every child to implement certain methods.
An interface is the pure version, only method rules and no shared code. 
C# has an interface keyword,
 while Python uses an ABC with only abstract methods.'''


from abc import ABC,abstractmethod

class Task(ABC):

    @abstractmethod
    def summary(self):
        pass




class Reading(Task):

    def summary(self):
        return f" Reading: {self.title}"

    def __init__(self,title):
        super().__init__()
        self.title=title

t=Reading("ch1")
print(t.summary())