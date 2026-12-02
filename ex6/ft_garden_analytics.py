#!/usr/bin/env python3

class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = self.Stats()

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
        self._stats.record_grow()
        self.set_height(self.get_height() + growth, announce=False)

    def age(self, days: int = 1) -> None:
        self._stats.record_age()
        self.set_age(self.get_age() + days, announce=False)

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {round(self._height, 1)}cm, {self._age} days old")

    def display_stats(self) -> None:
        self._stats.display()

    @staticmethod
    def is_older(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def bloom(self, seeds: int = 42) -> None:
        super().bloom()
        self._seeds = seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls: int = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    _stats: Stats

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
        self._stats.record_shade()
        print(f"Tree {self.name} now produces a shade of "
              f"{self.get_height()}cm long and {self.trunk_diameter}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            harvest_season: str
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value: float = 0.0

    def grow(self, growth: float) -> None:
        super().grow(growth)
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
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
    print("=== Check year-old")

    print(f"Is 30 days more than a year? -> {Plant.is_older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older(400)}")
    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    show_stats(rose)
    print(f"[Asking the {rose.name} to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    show_stats(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_stats(oak)
    print(f"[Asking the {oak.name} to produce shade]")
    oak.produce_shade()
    show_stats(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    show_stats(sunflower)
    print()

    print("=== Anonymous")
    anon = Plant.anonymous()
    anon.show()
    show_stats(anon)
