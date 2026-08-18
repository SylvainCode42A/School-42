from ex4.TournamentCard import TournamentCard


class TournamentPlatform:
    def __init__(self) -> None:
        self._cards: dict[str, TournamentCard] = {}
        self._matches: list[dict] = []

    def register_card(self, card: TournamentCard) -> str:
        card_id = f"{'_'.join(card.name.split()[1:]).lower()}_001"
        count = 1
        base = card_id[:-4]
        while card_id in self._cards:
            count += 1
            card_id = f"{base}_{count:03d}"
        self._cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        if card1_id not in self._cards:
            raise KeyError(f"Card '{card1_id}' not registered.")
        if card2_id not in self._cards:
            raise KeyError(f"Card '{card2_id}' not registered.")

        c1 = self._cards[card1_id]
        c2 = self._cards[card2_id]

        if c1.attack_power > c2.attack_power or (
            c1.attack_power == c2.attack_power
            and c1.calculate_rating() >= c2.calculate_rating()
        ):
            winner, loser = c1, c2
            winner_id, loser_id = card1_id, card2_id
        else:
            winner, loser = c2, c1
            winner_id, loser_id = card2_id, card1_id

        winner.update_wins(1)
        loser.update_losses(1)

        result = {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.calculate_rating(),
            "loser_rating": loser.calculate_rating(),
        }
        self._matches.append(result)
        return result

    def get_leaderboard(self) -> list:
        ranked = sorted(
            self._cards.items(),
            key=lambda item: item[1].calculate_rating(),
            reverse=True,
        )
        leaderboard = []
        for position, (card_id, card) in enumerate(ranked, start=1):
            info = card.get_rank_info()
            info["position"] = position
            info["id"] = card_id
            leaderboard.append(info)
        return leaderboard

    def generate_tournament_report(self) -> dict:
        if not self._cards:
            avg_rating = 0
        else:
            avg_rating = sum(
                c.calculate_rating() for c in self._cards.values()
            ) // len(self._cards)
        return {
            "total_cards": len(self._cards),
            "matches_played": len(self._matches),
            "avg_rating": avg_rating,
            "platform_status": "active",
        }
