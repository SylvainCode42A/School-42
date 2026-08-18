from ex0.CreatureCard import CreatureCard
from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        player_targets = [
            t for t in available_targets
            if isinstance(t, str) and "Player" in t
        ]
        other_targets = [
            t for t in available_targets if t not in player_targets
        ]
        return player_targets + other_targets

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        sorted_hand = sorted(hand, key=lambda c: c.cost)
        mana = 10
        cards_played = []
        mana_used = 0
        damage = 0

        for card in sorted_hand:
            if card.cost <= mana:
                mana -= card.cost
                mana_used += card.cost
                cards_played.append(card.name)
                if isinstance(card, CreatureCard):
                    damage += card.attack

        targets = self.prioritize_targets(["Enemy Player"])

        return {
            "strategy": self.get_strategy_name(),
            "actions": {
                "cards_played": cards_played,
                "mana_used": mana_used,
                "targets_attacked": targets,
                "damage_dealt": damage,
            },
        }
