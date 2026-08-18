class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.__height = height
        self.__age = age

    def plant_ok(self) -> None:
        print(f"Plant created: {self.name}")
        print(f"Height updated: {self.__height}cm [OK]")
        print(f"Age updated: {self.__age} days [OK]")

    def set_height(self, h: int) -> None:
        if h < 0:
            print(f"Invalid operation attempted: height {h}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = h
            print(f"Height updated: {self.__height}cm [OK]")

    def set_age(self, a: int) -> None:
        if a < 0:
            print(f"Invalid operation attempted: age {a} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__age = a
            print(f"Age updated: {self.__age} days [OK]")

    def get_height(self) -> int:
        return self.__height

    def get_age(self) -> int:
        return self.__age


if __name__ == "__main__":
    plant = SecurePlant("Rose", 25, 30)
    print("=== Garden Security System ===")
    plant.plant_ok()
    plant.set_height(-5)
    height = plant.get_height()
    age = plant.get_age()
    print(f"Current plant: {plant.name} ({height}cm, {age} days)")
