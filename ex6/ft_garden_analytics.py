#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        self._stats = self.Stats()

    def grow(self, amount: float) -> None:
        self._height += amount
        self._stats._grow_calls += 1

    def age(self, days: int) -> None:
        self._age += days
        self._stats._age_calls += 1

    def show(self) -> None:
        self._stats._show_calls += 1
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

    def display_stats(self) -> None:
        self._stats.display()

    @staticmethod
    def is_older(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        print("=== Anonymous")
        return cls("Unknown plant", 0.0, 0)

    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")


class Flower(Plant):
    title = "Flower"

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        print(f"=== {self.title}")
        self.color = color
        super().__init__(name, height, age)
        self._is_blooming = False
        self.show()

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self._is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Seed(Flower):
    title = "Seed"

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        self._seeds = 0
        super().__init__(name, height, age, color)

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            trunk_diameter: float
    ) -> None:
        print("=== Tree")
        self.trunk_diameter = trunk_diameter
        super().__init__(name, height, age)
        self._shade_calls = 0
        self.show()

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def display_stats(self) -> None:
        super().display_stats()
        print(f"{self._shade_calls} shade")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            harvest_season: str,
            nutritional_value: float
    ) -> None:
        print("=== Vegetable")
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        super().__init__(name, height, age)
        self.show()

    def grow(self, amount: float) -> None:
        super().grow(8.0)
        self.nutritional_value += 0.5

    def age(self, days: int) -> None:
        super().age(1)
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {round(self.nutritional_value)}")


def show_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year old")

    print(f"Is 30 days more than a year? -> {Plant.is_older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older(400)}")
    print()

    rose = Flower("Rose", 15.0, 10, "Red")
    show_stats(rose)
    print(f"[Asking the {rose.name} to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    show_stats(rose)

    print()
    oak = Tree("Oak", 200.0, 365, 5.0)
    show_stats(oak)
    print(f"[Asking the {oak.name} to produce shade]")
    oak.produce_shade()
    show_stats(oak)

    print()
    sunflower = Seed("Sunflower", 80.0, 45, "Yellow")
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.bloom()
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.show()
    show_stats(sunflower)

    print()
    anon = Plant.anonymous()
    anon.show()
    show_stats(anon)
