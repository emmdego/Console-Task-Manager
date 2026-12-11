import json
from pathlib import Path

class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age}, city='{self.city}')"

    def __str__(self):
        return self.name

    def greetings(self):
        return f"Hello, I'm {self.name}"


FOLDER = Path("my_tests/json")
ARCHIVE = FOLDER / "people.json"

people = []

try:
    with open(ARCHIVE, "r", encoding="utf-8") as archive:
        data = json.load(archive)
except (FileNotFoundError, json.decoder.JSONDecodeError):
    data = []
finally:
    for d in data:
        people.append(Person(**d))

print(data)
print(people)

for person in people:
    print(vars(person))

print(people[1].city)
print(people[-1].greetings())