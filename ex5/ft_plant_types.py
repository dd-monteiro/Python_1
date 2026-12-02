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

    def set_height(self, height: float, announce: bool = True) -> None:
        if self._valid_height(height):
            self._height = height
            if announce:
                print(f"Height updated: {round(self._height)}cm")
        else:
            print("Height update rejected")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age: int, announce: bool = True) -> None:
        if self._valid_age(age):
            self._age = age
            if announce:
                print(f"Age updated: {self._age} days")
        else:
            print("Age update rejected")

    def get_age(self) -> int:
        return self._age

    def grow(self, growth: float) -> None:
        self.set_height(self.get_height() + growth, announce=False)

    def age(self) -> None:
        self.set_age(self.get_age() + 1, announce=False)

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self._is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{self.get_height()}cm long and {self.trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value: float = 0.0

    def grow(self, growth: float) -> None:
        super().grow(growth)
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {round(self.nutritional_value)}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(f"[asking the {rose.name} to bloom]")
    rose.bloom()
    rose.show()
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()
    print()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print(f"[make {tomato.name} grow and age for 20 days]")
    for _ in range(20):
        tomato.grow(2.1)
        tomato.age()
    tomato.show()
