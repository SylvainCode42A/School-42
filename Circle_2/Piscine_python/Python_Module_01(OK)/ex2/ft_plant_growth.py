class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age} days old"

    def growth(self) -> None:
        self.height += 1
        self.age += 1


def create_plants() -> list[Plant]:
    names = ["Rose", "Sunflower", "Cactus"]
    heights = [25, 80, 15]
    ages = [30, 45, 120]
    garden = []
    for i in range(3):
        garden.append(Plant(names[i], heights[i], ages[i]))
    return garden


def print_garden(garden :list[Plant], days_label: int) -> None:
    print(f"=== {days_label} ===")
    for plante in garden:
        print(plante.get_info())


def growth_plantes(garden: list[Plant], days: int) -> None:
    for day in range(days):
        for plantes in garden:
            plantes.growth()


if __name__ == "__main__":
    garden = create_plants()
    print_garden(garden, "Day 1")
    growth_plantes(garden, 7)
    print_garden(garden, "Day 7")
    print("Growth this week: + 7 cm")
