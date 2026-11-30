#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age_days

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age_days} days old")

    def grow(self, growth: float) -> None:
        self.height += growth

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    growth = 0.8
    for n in range(1, 8):
        print(f"=== Day {n} ===")
        rose.grow(growth)
        rose.age()
        rose.show()
    print(f"Growth this week: {round(growth * 7, 1)}cm")
