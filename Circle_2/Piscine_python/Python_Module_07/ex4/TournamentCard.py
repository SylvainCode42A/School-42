from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable

_BASE_RATING = 1200
_WIN_DELTA = 16
_LOSS_DELTA = 16


class TournamentCard(Card, Combatable, Rankable):

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack: int,
        health: int,
    ) -> None:
        Card.__init__(self, name, cost, rarity)
        self.attack_power = attack
        self.health = health
        self._wins: int = 0
        self._losses: int = 0
        self._rating: int = _BASE_RATING

    # ------------------------------------------------------------------ Card
    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Tournament card deployed to battlefield",
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()
        info["type"] = "TournamentCard"
        info["attack"] = self.attack_power
        info["health"] = self.health
        return info

    # -------------------------------------------------------------- Combatable
    def attack(self, target) -> dict:
        target_name = (
            target.name if hasattr(target, "name") else str(target)
        )
        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power,
            "combat_type": "tournament",
        }

    def defend(self, incoming_damage: int) -> dict:
        self.health = max(0, self.health - incoming_damage)
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "health_remaining": self.health,
            "still_alive": self.health > 0,
        }

    def get_combat_stats(self) -> dict:
        return {
            "name": self.name,
            "attack": self.attack_power,
            "health": self.health,
        }

    # --------------------------------------------------------------- Rankable
    def calculate_rating(self) -> int:
        return self._rating

    def update_wins(self, wins: int) -> None:
        self._wins += wins
        self._rating += _WIN_DELTA * wins

    def update_losses(self, losses: int) -> None:
        self._losses += losses
        self._rating = max(0, self._rating - _LOSS_DELTA * losses)

    def get_rank_info(self) -> dict:
        return {
            "name": self.name,
            "rating": self._rating,
            "wins": self._wins,
            "losses": self._losses,
            "record": f"{self._wins}-{self._losses}",
        }

    # --------------------------------------------------- Tournament helpers
    def get_tournament_stats(self) -> dict:
        stats = self.get_card_info()
        stats.update(self.get_rank_info())
        return stats
