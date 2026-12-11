from enum import Enum
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
CHARACTERS_DATA = BASE_DIR / "characters.json"

class CharacterBreeds(Enum):
    HUMAN = "human"
    SAIYAJIN = "saiyajin"
    NAMEKIAN = "namekian"
    COLD_DINASTY = "cold dinasty"

class Character:
    def __init__(self, name, ki, breed=CharacterBreeds):
        self.__name = name
        self.__ki = ki
        self.__breed = breed

    def __repr__(self):
        return f"Character(name='{self.__name}', ki={self.__ki}, breed='{self.__breed}')"

    def to_dict(self):
        return {"name": self.__name, "ki": self.__ki, "breed": self.__breed.value}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data["name"],
            ki=data["ki"],
            breed=CharacterBreeds(data["breed"])
        )


class CharacterDataManager:
    def __init__(self, file):
        self.__file = file
        self.__characters = [Character("Goku", 3000000, CharacterBreeds.SAIYAJIN)] if len(self.__load_characters()) == 0 else self.__load_characters()

    @property
    def characters(self):
        return self.__characters

    def __load_characters(self):
        try:
            with open(self.__file, "r", encoding="utf-8") as archive:
                raw_data = json.load(archive)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            raw_data = []
        finally:
            return [Character.from_dict(d) for d in raw_data]

    def save_characters(self):
        data_for_json = [o.to_dict() for o in self.__characters]
        with open(self.__file, "w", encoding="utf-8") as archive:
            json.dump(
                [d for d in data_for_json], archive, ensure_ascii=False, indent=4
            )

character_manager = CharacterDataManager(CHARACTERS_DATA)
print(character_manager.characters)
character_manager.save_characters()