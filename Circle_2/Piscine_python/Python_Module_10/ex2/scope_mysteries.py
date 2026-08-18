def mage_counter() -> callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> callable:
    result = initial_power

    def add_power():
        nonlocal result
        result += 30
        return result
    return add_power


def enchantment_factory(enchantment_type: str) -> callable:
    base = enchantment_type

    def completed_base(base_str: str):
        return f"{base} {base_str}"
    return completed_base


def memory_vault() -> dict[str, callable]:
    memory = {}

    def store(key, value):
        memory[key] = value

    def recall(key):
        if key in memory:
            return memory[key]
        return "Memory not found"

    return {
        "store": store,
        "recall": recall
    }


def main():
    print("\nTesting mage counter...")
    mage = mage_counter()
    i = 0
    while i < 3:
        print(f"Call {i}: {mage()}")
        i += 1

    spell = spell_accumulator(10)
    while i < 6:
        spell()
        i += 1

    print("\nTesting enchantment factory...")

    enchantment = enchantment_factory("Flaming")
    print(enchantment("Sword"))

    enchantment = enchantment_factory("Frozen")
    print(enchantment("Shield"))

    print("\nTesting memory vault...")

    vault = memory_vault()

    vault["store"]("weapon", "Sword")
    vault["store"]("spell", "Fireball")

    print(vault["recall"]("weapon"))
    print(vault["recall"]("spell"))
    print(vault["recall"]("mana"))


if __name__ == "__main__":
    main()
