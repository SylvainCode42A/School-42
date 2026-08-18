class Plant:
    def __init__(self, name: str, water: int, sun: int) -> None:
        self.name = name
        self.water = water
        self.sun = sun


class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self.all_plants: list[Plant] = []

    def add_plants(self, plant: Plant) -> None:
        try:
            if plant.name == "":
                raise PlantError("Error adding plant:"
                                " Plant name cannot be empty!")
            self.all_plants.append(plant)
            print(f"Added {plant.name} successfully")
        except GardenError as e:
            print(e)

    def watering_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.all_plants:
                if plant.water <= 0:
                    raise WaterError("Plant water min is 1")
                plant.water += 1
                print(f"Watering {plant.name} - success")
        except GardenError as e:
            print(e)
        finally:
            print("Closing watering system (cleanup)")

    def checker_health(self) -> None:
        print("\nChecking plant health...")
        try:
            for plant in self.all_plants:
                if plant.water > 10:
                    raise PlantError(f"Error checking {plant.name}: "
                                    f"Water level {plant.water} is "
                                    f"too high (max 10)")
                print(f"{plant.name}: healthy (water: {plant.water}, "
                      f"sun: {plant.sun})")
        except GardenError as e:
            print(e)

    @staticmethod
    def error() -> None:
        try:
            raise GardenError("Not enough water in tank")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("System recovered and continuing...")


def test_garden_management() -> None:
    tomato = Plant("tomato", 5, 8)
    lettuce = Plant("lettuce", 11, 6)
    mystery = Plant("", 3, 5)
    manager = GardenManager()

    print("Adding plants to garden...")
    manager.add_plants(tomato)
    manager.add_plants(lettuce)
    manager.add_plants(mystery)

    print("\nWatering plants...")
    manager.watering_plants()

    manager.checker_health()

    print("\nTesting error recovery...")
    GardenManager.error()


if __name__ == "__main__":
    print("=== Garden Management System ===\n")
    test_garden_management()
    print("\nGarden management system test complete!")
