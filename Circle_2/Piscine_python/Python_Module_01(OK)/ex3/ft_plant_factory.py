class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def get_info(self):
        return f"{self.name}: {self.height}cm, {self.age} days"


def create_elem() -> list[Plant]:
    names = ["Rose", "Oak", "Cactus", "Sunflower", "Fern"]
    heights = [25, 200, 5, 80, 15]
    ages = [30, 365, 90, 45, 120]
    plants = []
    for i in range(5):
        plants.append(Plant(names[i], heights[i], ages[i]))
    return plants


if __name__ == "__main__":
    garden = create_elem()
    print("=== Plant Factory Output ===")
    for plants in garden:
        print(plants.get_info())
    print(f"Total plants created: {len(garden)}")
