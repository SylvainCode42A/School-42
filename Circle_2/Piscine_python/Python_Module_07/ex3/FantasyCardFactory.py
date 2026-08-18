import random
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):

    _CREATURES = {
        "dragon": ("Fire Dragon", 5, "Legendary", 7, 5),
        "goblin": ("Goblin Warrior", 2, "Common", 3, 2),
        "knight": ("Iron Knight", 4, "Rare", 4, 6),
        "troll": ("Stone Troll", 3, "Common", 2, 7),
    }

    _SPELLS = {
        "fireball": ("Fireball", 4, "Rare", "damage"),
        "lightning": ("Lightning Bolt", 3, "Rare", "damage"),
        "heal": ("Holy Light", 2, "Common", "heal"),
        "curse": ("Shadow Curse", 3, "Uncommon", "debuff"),
    }

    _ARTIFACTS = {
        "mana_ring": ("Mana Ring", 2, "Uncommon", 4, "+1 mana per turn"),
        "staff": ("Arcane Staff", 3, "Rare", 3, "+2 spell damage"),
        "crystal": ("Mana Crystal", 1, "Common", 5, "+1 mana per turn"),
        "shield": ("Iron Shield", 2, "Common", 6, "Block 2 damage"),
    }

    def create_creature(
        self, name_or_power: str | int | None = None
    ) -> Card:
        key = (
            name_or_power
            if isinstance(name_or_power, str)
            and name_or_power in self._CREATURES
            else random.choice(list(self._CREATURES.keys()))
        )
        name, cost, rarity, attack, health = self._CREATURES[key]
        return CreatureCard(name, cost, rarity, attack, health)

    def create_spell(
        self, name_or_power: str | int | None = None
    ) -> Card:
        key = (
            name_or_power
            if isinstance(name_or_power, str)
            and name_or_power in self._SPELLS
            else random.choice(list(self._SPELLS.keys()))
        )
        name, cost, rarity, effect = self._SPELLS[key]
        return SpellCard(name, cost, rarity, effect)

    def create_artifact(
        self, name_or_power: str | int | None = None
    ) -> Card:
        key = (
            name_or_power
            if isinstance(name_or_power, str)
            and name_or_power in self._ARTIFACTS
            else random.choice(list(self._ARTIFACTS.keys()))
        )
        name, cost, rarity, durability, effect = self._ARTIFACTS[key]
        return ArtifactCard(name, cost, rarity, durability, effect)

    def create_themed_deck(self, size: int) -> dict:
        cards = []
        third = size // 3
        for _ in range(third):
            cards.append(self.create_creature())
        for _ in range(third):
            cards.append(self.create_spell())
        for _ in range(size - 2 * third):
            cards.append(self.create_artifact())
        return {"theme": "Fantasy", "size": len(cards), "cards": cards}

    def get_supported_types(self) -> dict:
        return {
            "creatures": list(self._CREATURES.keys()),
            "spells": list(self._SPELLS.keys()),
            "artifacts": list(self._ARTIFACTS.keys()),
        }
