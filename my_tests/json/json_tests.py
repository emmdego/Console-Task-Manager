# Testing the json library in python and its limits
## .dump for exporting and .loads for importing
import json
from pathlib import Path

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price




coffee = Product("Coffee", 13000)
bread = Product("Bread", 4000)
milk = Product("Milk", 7000)

products = [coffee, bread, milk]

FOLDER = Path("my_tests/json")
ARCHIVE = FOLDER / "products.json"

data_for_json = [vars(o) for o in products]

print(data_for_json)

with open(ARCHIVE, "w", encoding="utf-8") as file:
    json.dump(
        [vars(o) for o in products], file, indent=2, ensure_ascii=False
    )


