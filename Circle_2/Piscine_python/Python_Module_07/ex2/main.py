from ex2.EliteCard import EliteCard


def main() -> None:
    print("\n=== DataDeck Ability System ===")

    warrior = EliteCard("Arcane Warrior", 6, "Legendary", 5, 10, 8)

    print("\nEliteCard capabilities:")
    print("- Card: ['play', 'get_card_info', 'is_playable']")
    print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']")

    print(f"\nPlaying {warrior.name} (Elite Card):")

    print("\nCombat phase:")
    attack_result = warrior.attack("Enemy")
    print(f"Attack result: {attack_result}")
    defend_result = warrior.defend(5)
    print(f"Defense result: {defend_result}")

    print("\nMagic phase:")
    spell_result = warrior.cast_spell("Fireball", ["Enemy1", "Enemy2"])
    print(f"Spell cast: {spell_result}")
    mana_result = warrior.channel_mana(3)
    print(f"Mana channel: {mana_result}")

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
