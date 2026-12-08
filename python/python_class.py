class Animal:
    def eat(self):
        print("Animal is eating")
    def run(self):
        print("Animal is running")
    def make_sound(self):
        print("Animal is making sound")

a = Animal()
a.eat()
a.run()
a.make_sound()

class Dog(Animal):
    def make_sound(self):
        print("Dog is barking")
class cat(Animal):
     pass
b = Dog()
c = cat()

b.make_sound()
c.make_sound()