from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self._factory: CardFactory | None = None
        self._strategy: GameStrategy | None = None
        self._turns_simulated: int = 0
        self._total_damage: int = 0
        self._cards_created: int = 0
        self._hand: list = []

    def configure_engine(
        self,
        factory: CardFactory,
        strategy: GameStrategy,
    ) -> None:
        self._factory = factory
        self._strategy = strategy
        self._hand = [
            self._factory.create_creature("dragon"),
            self._factory.create_creature("goblin"),
            self._factory.create_spell("lightning"),
        ]
        self._cards_created = len(self._hand)

    def simulate_turn(self) -> dict:
        if self._factory is None or self._strategy is None:
            raise RuntimeError(
                "Engine not configured. Call configure_engine() first."
            )
        hand_summary = [
            f"{c.name} ({c.cost})" for c in self._hand
        ]
        result = self._strategy.execute_turn(self._hand, [])
        damage = result["actions"].get("damage_dealt", 0)
        self._total_damage += damage
        self._turns_simulated += 1
        return {
            "hand": hand_summary,
            "turn_execution": result,
        }

    def get_engine_status(self) -> dict:
        strategy_name = (
            self._strategy.get_strategy_name()
            if self._strategy
            else "None"
        )
        return {
            "turns_simulated": self._turns_simulated,
            "strategy_used": strategy_name,
            "total_damage": self._total_damage,
            "cards_created": self._cards_created,
        }
