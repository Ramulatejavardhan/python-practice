class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("bow bow")
class Cat(Animal):
    def bark(self):
        print("meow meow")
d=Dog()
d.eat()
d.bark()
c=Cat()
c.bark()