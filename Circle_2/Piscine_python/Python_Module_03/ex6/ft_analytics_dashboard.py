if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===\n")

    ps = ["alice", "bob", "charlie", "diana"]
    scores = [2300, 1800, 2150, 0]
    achievements = [
        ["first_kill", "level_5", "level_10"],
        ["first_kill", "level_3"],
        ["level_10", "boss_slayer"],
        ["first_kill", "level_7"]
    ]
    regions = ["north", "east", "central", "north"]

    print("=== List Comprehension Examples ===")
    high_scorers = [p for p, s in zip(ps, scores) if s > 2000]
    print(f"High scorers (>2000): {high_scorers}")
    double_scorer = [score * 2 for score in scores]
    print(f"Scores doubled: {double_scorer}")
    active_player = [p for p, s in zip(ps, scores) if s > 0]
    print(f"Active players: {active_player}")

    print("\n=== Dict Comprehension Examples ===")
    players_scores = {p: s for p, s in zip(ps, scores) if s > 0}
    print(f"Player scores: {players_scores}")
    scores_categorie = {
        'high': sum(1 for score in scores if score > 2000),
        'medium': sum(1 for score in scores if 1500 <= score <= 2000),
        'low': sum(1 for score in scores if score < 1500)
    }
    print(f"Score categories: {scores_categorie}")
    len_player = len(ps)
    achievements_count = {p: len(a) for p, a in zip(ps, achievements)}
    print(f"Achievement counts: {achievements_count}")

    print("\n=== Set Comprehension Examples ===")
    unique_players = {player for player in ps}
    unique_achievements = {a for aa in achievements for a in aa}
    print(f"Unique players: {unique_players}")
    print(f"Unique achievements: {unique_achievements}")
    activate_regions = {region for region in regions}
    print(f"Active regions: {activate_regions}")

    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(ps)}")
    print(f"Total unique achievements: {len(unique_achievements)}")
    average_score = sum(scores) / len(scores)
    print(f"Average score: {average_score}")

    pos_max = 0
    i = 0
    score_max = scores[0]
    while i < len(scores):
        if scores[i] > score_max:
            score_max = scores[i]
            pos_max = i
        i += 1
    best_player = (ps[pos_max], scores[pos_max], len(achievements[pos_max]))
    print(f"Top performer: {best_player[0]} ({best_player[1]} "
          f"points, {best_player[2]} achievements)")
