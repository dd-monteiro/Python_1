class Plant:
    def __init__(self, name: str, hight: float, days: int) -> None:
        self.name = name
        self.height = hight
        self.days = days
        self.growth = float(0)

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.days} days old")

    def grow(self) -> None:
        self.height += 0.8
        self.growth += 0.8

    def age(self) -> None:
        self.days += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.growth}cm")
