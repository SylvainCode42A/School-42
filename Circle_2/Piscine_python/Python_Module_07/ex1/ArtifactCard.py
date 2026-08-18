from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        durability: int,
        effect: str,
    ) -> None:
        if not isinstance(durability, int) or durability <= 0:
            raise ValueError("durability must be a positive integer")
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect
        self._remaining = durability

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": f"Permanent: {self.effect}",
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()
        info["type"] = "Artifact"
        info["durability"] = self.durability
        info["effect"] = self.effect
        return info

    def activate_ability(self) -> dict:
        if self._remaining <= 0:
            return {
                "artifact": self.name,
                "activated": False,
                "reason": "Artifact destroyed",
            }
        self._remaining -= 1
        return {
            "artifact": self.name,
            "activated": True,
            "effect": self.effect,
            "durability_remaining": self._remaining,
        }
