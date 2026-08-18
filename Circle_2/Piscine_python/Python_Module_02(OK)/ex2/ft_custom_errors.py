class GardenError(Exception):
    pass


class PlantError(GardenError):
    def __init__(self) -> None:
        super().__init__("The tomato plant is wilting!")


class WaterError(GardenError):
    def __init__(self) -> None:
        super().__init__("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError()
    except GardenError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        raise WaterError()
    except GardenError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")
    errors = [PlantError(), WaterError()]
    for err in errors:
        try:
            raise err
        except GardenError as e:
            print(f"Caught a garden error: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_custom_errors()
    print("\nAll custom error types work correctly!")
