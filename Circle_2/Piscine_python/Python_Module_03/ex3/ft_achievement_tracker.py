class Player:
    def __init__(self, name: str) -> None:
        self.name = name
        self.achievement = set()


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    alice = Player("alice")
    bob = Player("bob")
    charlie = Player("charlie")
    all_players = [alice, bob, charlie]

    all_possible_achievements = {
        'level_10',
        'treasure_hunter',
        'boss_slayer',
        'speed_demon',
        'perfectionist',
        'first_kill',
        'collector'
    }
    alice.achievement = {
        'first_kill',
        'level_10',
        'treasure_hunter',
        'speed_demon'
    }
    bob.achievement = {
        'first_kill',
        'level_10',
        'boss_slayer',
        'collector'
    }
    charlie.achievement = {
        'level_10',
        'treasure_hunter',
        'boss_slayer',
        'speed_demon',
        'perfectionist'
    }

    print(f"Player {alice.name} achievements: {alice.achievement}")
    print(f"Player {bob.name} achievements: {bob.achievement}")
    print(f"Player {charlie.name} achievements: {charlie.achievement}")

    print("\n=== Achievement Analytics ===")
    all_achievements = set()
    for player in all_players:
        all_achievements.update(player.achievement)
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")

    common_to_all = alice.achievement.copy()
    for p in [bob, charlie]:
        common_to_all &= p.achievement
    print(f"Common to all players: {common_to_all}\n")

    rare_achievement = alice.achievement
    for p in [bob, charlie]:
        rare_achievement -= p.achievement
    print(f"Rare achievements (1 player): {rare_achievement}\n")

    common_to_alice_bob = alice.achievement.intersection(bob.achievement)
    print(f"{alice.name} vs {bob.name} common: {common_to_alice_bob}")

    unique_to_alice = alice.achievement - bob.achievement - charlie.achievement
    unique_to_bob = bob.achievement - alice.achievement - charlie.achievement

    print(f"{alice.name} unique: {unique_to_alice}")
    print(f"{bob.name} unique: {unique_to_bob}")
