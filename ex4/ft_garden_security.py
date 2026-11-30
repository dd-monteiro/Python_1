#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        print("Plant created: ", end="")
        self.show()

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

    def set_height(self, growth: float) -> None:
        if growth >= 0:
            self._height += growth
            print(f"Height updated: {round(self._height)}cm")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age) -> None:
        if age >= 0:
            self._age += age
            print(f"Age updated: {self._age} days")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print()
    rose.set_height(10)
    rose.set_age(20)
    print()
    rose.set_height(-10)
    rose.set_age(-20)
    print()
    print("Current state: ", end="")
    rose.show()
