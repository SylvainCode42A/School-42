from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main() -> None:
    print("\n=== DataDeck Deck Builder ===")
    print("\nBuilding deck with different card types...")

    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    bolt = SpellCard("Lightning Bolt", 3, "Rare", "damage")
    crystal = ArtifactCard("Mana Crystal", 2, "Common", 5, "+1 mana per turn")

    deck = Deck()
    deck.add_card(bolt)
    deck.add_card(crystal)
    deck.add_card(dragon)

    print(f"Deck stats: {deck.get_deck_stats()}")
    print("\nDrawing and playing cards:")

    for _ in range(3):
        print("")
        card = deck.draw_card()
        card_type = card.get_card_info().get("type", "Unknown")
        print(f"Drew: {card.name} ({card_type})")
        print(f"Play result: {card.play({})}")

    print(
        "\nPolymorphism in action: "
        "Same interface, different card behaviors!"
    )


if __name__ == "__main__":
    main()
