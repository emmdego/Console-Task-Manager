# Testing how the lists with classes works

class Person:
    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height


person1 = Person("Emmanuel", 18, 1.73)
person2 = Person("Lelouch", 18, 1.78)
person3 = Person("Eren", 19, 1.83)

people = [person1, person2, person3]

print(people[-1])
print(people[-1].name)

people[-1].name = "Eren Yeager"

print(people[-1].name)

for p in people:
    print(p.name)


people2 = [Person("Emmanuel", 18, 1.73), Person("Lelouch", 18, 1.78), Person("Eren", 19, 1.83)]

print(people2[1])
print(people2[1].name)

people2[1].name = "Lelouch vi Britannia"

print(people2[1].name)

for p in people2:
    print(p.name)


del people2[1]
for p in people2:
    print(p.name)


people2[1].eyes_color = "blue"
print(vars(people2[1]))
print(vars(people2[0]))
print(people2[1].eyes_color)


del people2[1].eyes_color
print(vars(people2[1]))
print(vars(people2[0]))

# print(people2[1].eyes_color) AttributeError: 'Person' object has no attribute 'eyes_color'

for o in people2:
    print(vars(o))