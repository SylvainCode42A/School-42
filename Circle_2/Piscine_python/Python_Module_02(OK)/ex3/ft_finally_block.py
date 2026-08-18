def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant not in ["tomato", "lettuce", "carrots"]:
                raise Exception(f"Error: Cannot water "
                                f"{plant} - invalid plant!")
            print(f"Watering {plant}")
    except Exception as e:
        print(e)
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    good_list = ["tomato", "lettuce", "carrots"]
    print("Testing normal watering...")
    water_plants(good_list)
    print("Watering completed successfully!\n")

    bad_list = ["tomato", "bird", "carrots"]
    print("Testing with error...")
    water_plants(bad_list)
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    test_watering_system()
