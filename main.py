from abc import ABC, abstractmethod

class Creature(ABC):

    @abstractmethod
    def action(self):
        pass


class Person(Creature):

    def action(self):
        print("I can walk and run")


class Reptile(Creature):

    def action(self):
        print("I can crawl")


class Pet(Creature):

    def action(self):
        print("I can bark")


class WildAnimal(Creature):

    def action(self):
        print("I can roar")


obj1 = Person()
obj1.action()

obj2 = Reptile()
obj2.action()

obj3 = Pet()
obj3.action()

obj4 = WildAnimal()
obj4.action()
