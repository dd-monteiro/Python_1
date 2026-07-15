class Plant:
    def __init__(self, name: str, hight: float, days: int) -> None:
        self.name = name
        self._height = hight
        self._days = days
        print("Plant created: ", end="")
        self.show()

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 2)}cm, ", end="")
        print(f"{self._days} days old")

    def set_grow(self, height) -> None:
        if height > 0:
            self._height += height
            print(f"Height updated: {self._height}cm")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def get_grow(self) -> float:
        return self._height

    def set_age(self, days) -> None:
        if days > 0:
            self._days += days
            print(f"Age updated: {self._days} days")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")

    def get_age(self) -> int:
        return self._days


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print()
    rose.set_grow(10)
    rose.set_age(20)
    print()
    rose.set_grow(-10)
    rose.set_age(-20)
    print()
    print("Current state: ", end="")
    print(f"{round(rose.get_grow(), 2)}cm, {rose.get_age()} days old")
