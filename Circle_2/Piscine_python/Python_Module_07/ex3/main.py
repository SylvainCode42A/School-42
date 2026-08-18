from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


def main() -> None:
    print("\n=== DataDeck Game Engine ===")
    print("\nConfiguring Fantasy Card Game...")

    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    engine = GameEngine()

    engine.configure_engine(factory, strategy)

    print("Factory: FantasyCardFactory")
    print("Strategy: AggressiveStrategy")
    print(f"Available types: {factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")
    turn = engine.simulate_turn()

    print(f"Hand: {turn['hand']}")
    print("\nTurn execution:")
    exec_data = turn["turn_execution"]
    print(f"Strategy: {exec_data['strategy']}")
    print(f"Actions: {exec_data['actions']}")

    print("\nGame Report:")
    print(engine.get_engine_status())

    print(
        "\nAbstract Factory + Strategy Pattern: "
        "Maximum flexibility achieved!"
    )


if __name__ == "__main__":
    main()
