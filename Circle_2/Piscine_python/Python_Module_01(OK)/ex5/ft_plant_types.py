class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> str:
        return f"{self.name} is blooming beautifully!"

    def __str__(self) -> str:
        return (
            f"{self.name} (Flower): "
            f"{self.height}cm, "
            f"{self.age} days, "
            f"{self.color} color"
        )


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> str:
        shade = (self.height / 100) * (self.trunk_diameter / 10)
        return f"{self.name} provides {shade} square meters of shade"

    def __str__(self) -> str:
        return (
            f"{self.name} (Tree): "
            f"{self.height}cm, "
            f"{self.age} days, "
            f"{self.trunk_diameter}cm diameter"
        )


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int, harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> str:
        return f"{self.name} is rich in {self.nutritional_value}"

    def __str__(self) -> str:
        return (
            f"{self.name} (Vegetable): "
            f"{self.height}cm, "
            f"{self.age} days, "
            f"{self.harvest_season} harvest"
        )


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    Rose = Flower("Rose", 25, 30, "red")
    print(Rose)
    print(Rose.bloom())
    Oak = Tree("Oak", 500, 1825, 50)
    print(Oak)
    print(Oak.produce_shade())
    Tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
    print(Tomato)
    print(Tomato.grow())
