class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


def create_plants() -> list[Plant]:
    names = ["Rose", "Sunflower", "Cactus"]
    heights = [25, 80, 15]
    ages = [30, 45, 120]
    garden = []
    for i in range(3):
        garden.append(Plant(names[i], heights[i], ages[i]))
    return garden


def print_initial(garden: list[Plant]) -> None:
    for plant in garden:
        print(f"{plant.name}: {plant.height}cm, {plant.age} days old")


if __name__ == "__main__":
    garden = create_plants()
    print("=== Garden Plant Registry ===")
    print_initial(garden)
