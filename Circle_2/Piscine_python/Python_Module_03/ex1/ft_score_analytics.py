import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")

    if (len(sys.argv) == 1):
        print("No scores provided!")
        print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        sys.exit(1)

    all_numbers = []
    len_sys = len(sys.argv) - 1
    for arg in sys.argv[1:]:
        try:
            all_numbers.append(int(arg))
        except ValueError: 
            print(f"Ignored invalid score: '{arg}'")

    print(f"Scores processed: {all_numbers}")

    total_player = len(all_numbers)
    print(f"Total players: {total_player}")

    total_score = sum(all_numbers)
    print(f"Total score: {total_score}")

    average_score = total_score / total_player
    print(f"Average score: {average_score}")

    print(f"High score: {max(all_numbers)}")
    print(f"Low score: {min(all_numbers)}")

    score_range = max(all_numbers) - min(all_numbers)
    print(f"Score range: {score_range}")
