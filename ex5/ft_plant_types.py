class Plant:
    def __init__(self, name: str, hight: float, days: int) -> None:
        self.name = name
        self._height = hight
        self._days = days
        print("Plant created: ", end="")
        self.show()
    
    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 2)}cm, {self._days} days old")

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
    
class Flower(Plant):

class Tree(Plant):

class Vegetable(Plant):

if __name__ == "__main__":
    print("=== Garden Plant Types ===")