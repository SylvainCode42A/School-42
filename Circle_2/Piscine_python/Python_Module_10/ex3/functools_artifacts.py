from functools import partial, reduce, lru_cache, singledispatch
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        return reduce(operator.add, spells)

    elif operation == "multiply":
        return reduce(operator.mul, spells)

    elif operation == "max":
        return reduce(max, spells)

    elif operation == "min":
        return reduce(min, spells)

    else:
        raise ValueError("Invalid operation")


def function(power: int, element: str, target: str):
    return f"{element} -> {target} ({power})"


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    return {
        "fire_enchant": partial(base_enchantment, 50, "fire"),
        "ice_enchant": partial(base_enchantment, 50, "ice"),
        "lightning_enchant": partial(base_enchantment, 50, "lightning")
    }


def memoized_fibonacci(n: int) -> int:

    @lru_cache(maxsize=128)
    def fibonacci(n):
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    return fibonacci(n)


def spell_dispatcher() -> callable:

    @singledispatch
    def spell(x):
        return "Unknown value"

    @spell.register
    def _(x: int):
        return "Value is a int"

    @spell.register
    def _(x: str):
        return "Value is a str"

    @spell.register
    def _(x: list):
        return "Value is a list"

    return spell


def main():

    spell = [1, 2, 3, 4, 5]

    print("\nTesting spell reducer...")
    print(f"Sum: {spell_reducer(spell, 'add')}")
    print(f"Product: {spell_reducer(spell, 'multiply')}")
    print(f"Max: {spell_reducer(spell, 'max')}")

    result = partial_enchanter(function)
    result["fire_enchant"]("player1")
    result["ice_enchant"]("player2")
    result["lightning_enchant"]("player3")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    dispatcher = spell_dispatcher()
    dispatcher(9)
    dispatcher("value")
    dispatcher([1, 2, 3, 4, 5])


if __name__ == "__main__":
    main()
