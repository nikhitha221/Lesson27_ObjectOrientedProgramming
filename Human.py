class Person:
    species = "Human"

    def __init__(self, name, age):
        self.name = name
        self.age = age

Human1 = Person("Nikki", 15)
Human2 = Person("Nikhil", 13)

print("The species for first person is", Human1.species)
print("The species for second person is", Human2.species)
print("Person 1 is called {}".format(Human1.name))
print("Person 2 is called {}".format(Human2.name))
print("Person 1 is  {} years old".format(Human1.age))
print("Person 2 is  {} years old".format(Human2.age))