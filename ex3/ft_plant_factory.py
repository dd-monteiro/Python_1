class Plant:
    def __init__(self, name: str, hight: float, days: int) -> None:
        self.name = name
        self.height = hight
        self.days = days
        self.growth = float(0)
        print("Created: ", end="")
        self.show()

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.days} days old")

    def grow(self) -> None:
        self.height += 0.8
        self.growth += 0.8

    def age(self) -> None:
        self.days += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)
