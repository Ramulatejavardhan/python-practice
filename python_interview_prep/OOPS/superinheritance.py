class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def eat(self):
        super().eat()
        print("Dog is eating")
d = Dog()
d.eat()