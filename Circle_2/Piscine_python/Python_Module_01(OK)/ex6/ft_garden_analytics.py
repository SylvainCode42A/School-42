class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def __str__(self) -> str:
        return f"- {self.name}: {self.height}cm"


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def __str__(self) -> str:
        return (
            f"{self.name}: "
            f"{self.height}cm, "
            f"{self.color} flowers (blooming)"
        )


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, age: int, color: str, prize_point: int) -> None:
        super().__init__(name, height, age, color)
        self.prize_point = prize_point

    def __str__(self) -> str:
        return (
            f"- {self.name}: "
            f"{self.height}cm, "
            f"{self.color} flowers (blooming), "
            f"Prize points: {self.prize_point}"
        )


class Garden:
    def __init__(self, name: str) -> None:
        self.name = name
        self.plants = []

    def add_plant(self, plant: Plant) -> str:
        self.plants.append(plant)
        return f"Added {plant.name} to {self.name}'s garden"

    def grow_plants(self) -> None:
        print(f"{self.name} is helping all plants grow...")
        for plant in self.plants:
            print(f"{plant.name} grew 1cm")
            plant.height += 1


class GardenManager():
    def __init__(self, all_gardens: list) -> None:
        self.all_gardens = all_gardens

    def add_garden(self, garden: Garden) -> None:
        self.all_gardens.append(garden)
    
    @classmethod
    def create_garden_network(cls) -> list:
        return cls([])


    class GardenStats:
        @staticmethod
        def plants_types(all_gardens: list[Garden]) -> tuple:
            regular = 0
            flowering = 0
            prize = 0
            for garden in all_gardens:
                for plant in garden.plants:
                    if isinstance(plant, PrizeFlower):
                        prize += 1
                    elif isinstance(plant, FloweringPlant):
                        flowering += 1
                    elif isinstance(plant, Plant):
                        regular += 1
            return regular, flowering, prize

        @staticmethod
        def height_verif(all_gardens: list[Garden]) -> bool:
            for garden in all_gardens:
                for plant in garden.plants:
                    if plant.height <= 0:
                        return False
            return True

        @staticmethod
        def total_growth_after_up(all_gardens: list[Garden], height_actual: int) -> int:
            all_growth = 0
            for garden in all_gardens:
                for plant in garden.plants:
                    all_growth += plant.height
            return all_growth - height_actual

        @staticmethod
        def garden_scores(garden: list[Garden]) -> int:
            score = 0
            for plant in garden.plants:
                score += plant.height
                if isinstance(plant, PrizeFlower):
                    score += plant.prize_point
                elif isinstance(plant, FloweringPlant):
                    score += 5
            return score

    @staticmethod
    def garden_report(all_gardens: list[Garden]) -> None:
        for garden in all_gardens:
            print(f"\n=== {garden.name}'s Garden Report ===")
            print("Plants in garden:")
            for plant in garden.plants:
                print(plant)


if __name__ == "__main__":
    print("=== Garden Management System Demo ===\n")

    alice_garden = Garden("Alice")
    bob_garden = Garden("Bob")
    gardenManager = GardenManager.create_garden_network()

    oak = Plant("Oak", 100, 1000)
    rose = FloweringPlant("Rose", 30, 30, "red")
    sunflower = PrizeFlower("Sunflower", 50, 50, "yellow", 10)

    print(alice_garden.add_plant(oak))
    print(alice_garden.add_plant(rose))
    print(alice_garden.add_plant(sunflower))
    print("\n")

    gardenManager.all_gardens.append(alice_garden)
    gardenManager.all_gardens.append(bob_garden)

    height_total = 0
    count_garden = 0
    for garden in gardenManager.all_gardens:
        count_garden += 1
        for plant in garden.plants:
            height_total += plant.height

    for garden in gardenManager.all_gardens:
        garden.grow_plants()

    gardenManager.garden_report(gardenManager.all_gardens)

    plant_added = 0
    for garden in gardenManager.all_gardens:
        for plant in garden.plants:
            plant_added += 1
    up_total = gardenManager.GardenStats.total_growth_after_up(
        gardenManager.all_gardens, height_total
        )
    regular, flowering, prize_flowers = gardenManager.GardenStats.plants_types(
        gardenManager.all_gardens
        )

    height_ok = gardenManager.GardenStats.height_verif(
        gardenManager.all_gardens
        )

    print(f"\nPlants added: {plant_added}, Total growth: {up_total}cm")
    print(f"Plant types: {regular} regular, "
          f"{flowering} flowering, {prize_flowers} "
          "prize_flowers\n")
    print(f"Height validation test: {height_ok}")
    print(f"Garden scores - Alice: "
          f"{gardenManager.GardenStats.garden_scores(alice_garden)}, "
          f"Bob: {gardenManager.GardenStats.garden_scores(bob_garden)}")
    print(f"Total gardens managed: {count_garden}")
