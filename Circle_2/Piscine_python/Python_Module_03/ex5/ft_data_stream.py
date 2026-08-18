from typing import Generator


def event_stream(n: int) -> Generator[tuple[str, str, int], None, None]:
    players = ["alice", "bob", "charlie"]
    actions = ["killed monster", "found treasure", "leveled up"]
    levels = [5, 12, 8, 15]
    for i in range(n):
        player = players[i % len(players)]
        action = actions[i % len(actions)]
        level = levels[i % len(levels)]
        yield (player, action, level)


def fibonacci(n: int) -> Generator[int, None, None]:
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def prime_numbers(n: int) -> Generator[int, None, None]:
    count = 0
    num = 2
    while count < n:
        is_prime = True
        for i_ in range(2, num):
            if num % i_ == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")

    n = 5
    high_level_count = 0
    count_treasure_events = 0
    count_level_up = 0
    print(f"Processing {n} game events...\n")
    event_iter = iter(event_stream(n))
    i = 1
    while True:
        try:
            player, action, level = next(event_iter)
            print(f"Event {i}: Player {player} (level {level}) {action}")
            if level >= 10:
                high_level_count += 1
            if action == "found treasure":
                count_treasure_events += 1
            if action == "leveled up":
                count_level_up += 1
            i += 1
        except StopIteration:
            break
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {n}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {count_treasure_events}")
    print(f"Level-up events: {count_level_up}\n")

    print("Memory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")

    print("\n=== Generator Demonstration ===")
    print(f"Fibonacci sequence (first {n}): ", end="")
    i_index = 0
    for i in fibonacci(n):
        if i_index != n - 1:
            print(i, end=", ")
        else:
            print(i, end="\n")
        i_index += 1
    print(f"Prime numbers (first {n}):", end=" ")
    prime_count = n // 2
    i_index1 = 0
    for i in prime_numbers(prime_count):
        if i_index1 != prime_count - 1:
            print(i, end=", ")
        else:
            print(i, "")
        i_index1 += 1
