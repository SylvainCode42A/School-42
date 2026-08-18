from ex0.Card import Card


class SpellCard(Card):
    VALID_EFFECTS = {"damage", "heal", "buff", "debuff"}

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        effect_type: str,
    ) -> None:
        if effect_type not in self.VALID_EFFECTS:
            raise ValueError(
                f"effect_type must be one of {self.VALID_EFFECTS}"
            )
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self._used = False

    def play(self, game_state: dict) -> dict:
        self._used = True
        effect_map = {
            "damage": f"Deal {self.cost} damage to target",
            "heal": f"Restore {self.cost * 2} health",
            "buff": f"Grant +{self.cost} attack to target",
            "debuff": f"Apply -{self.cost} attack to enemy",
        }
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": effect_map.get(self.effect_type, "Spell resolved"),
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()
        info["type"] = "Spell"
        info["effect_type"] = self.effect_type
        return info

    def resolve_effect(self, targets: list) -> dict:
        target_names = [
            t.name if hasattr(t, "name") else str(t) for t in targets
        ]
        return {
            "spell": self.name,
            "effect_type": self.effect_type,
            "targets": target_names,
            "resolved": True,
        }
