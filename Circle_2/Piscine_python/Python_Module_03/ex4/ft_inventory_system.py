import sys


def take_input() -> None:
    inventory = {}
    for i in sys.argv[1:]:
        try:
            key, value = i.split(":")
            inventory[key] = int(value)
        except ValueError:
            print(f"Ignored invalid input: {i}")
            continue

    total_count_items = sum(inventory.values())
    print(f"Total items in inventory: {total_count_items}")
    total_count_object = len(inventory)
    print(f"Unique item types: {total_count_object}")

    print("\n=== Current Inventory ===")
    for key, value in inventory.items():
        prct = (value / total_count_items) * 100
        print(f"{key}: {value} units ({prct:.1f}%)")

    print("\n=== Inventory Statistics ===")
    inventorymax = 0
    inventorymax_item = ""
    for key, value in inventory.items():
        if value > inventorymax:
            inventorymax_item = key
            inventorymax = value
    print(f"Most abundant: {inventorymax_item} ({inventorymax} units)")

    inventorymin = inventorymax
    inventorymin_item = ""
    for key, value in inventory.items():
        if value < inventorymin:
            inventorymin_item = key
            inventorymin = value
    print(f"Least abundant: {inventorymin_item} ({inventorymin} units)")

    print("\n=== Item Categories ===")
    moderate = {}
    scarce = {}
    for key, value in inventory.items():
        if value >= 5:
            moderate[key] = value
        else:
            scarce[key] = value
    print(f"Moderate: {moderate}")
    print(f"Scarce: {scarce}")

    print("\n=== Management Suggestions ===")
    restock = {}
    for key, value in scarce.items():
        if value <= 1:
            restock[key] = value
    print(f"Restock needed: {restock}")

    print("\n=== Dictionary Properties Demo ===")
    print("Dictionary keys: ", end="")
    for key in inventory.keys():
        print(key, end=" ")
    print("\nDictionary values: ", end="")
    for value in inventory.values():
        print(value, end=" ")

    print(f"\nSample lookup - 'sword' in inventory: {'sword' in inventory}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    take_input()
