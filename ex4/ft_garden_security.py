#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0

        if self._valid_height(height):
            self._height = height
        if self._valid_age(age):
            self._age = age

    def _valid_height(self, height: float) -> bool:
        if height >= 0:
            return True
        print(f"{self.name}: Error, height can't be negative")
        return False

    def _valid_age(self, age: int) -> bool:
        if age >= 0:
            return True
        print(f"{self.name}: Error, age can't be negative")
        return False

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

    def set_height(self, height: float) -> None:
        if self._valid_height(height):
            self._height = height
            print(f"Height updated: {round(self._height)}cm")
        else:
            print("Height update rejected")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age: int) -> None:
        if self._valid_age(age):
            self._age = age
            print(f"Age updated: {self._age} days")
        else:
            print("Age update rejected")

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25.0)
    rose.set_age(30)
    print()

    rose.set_height(-10.0)
    rose.set_age(-20)
    print()

    print("Current state: ", end="")
    rose.show()
