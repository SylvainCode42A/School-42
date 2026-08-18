def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return list(sorted(artifacts, key=lambda x: x["power"], reverse=True))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    powers = list(map(lambda x: x["power"], mages))

    max_power = max(powers)
    min_power = min(powers)
    avg_power = round(sum(powers) / len(powers), 2)

    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power
    }


def main():
    artifacts = [
        {'name': "Fire Staff", 'power': 92, 'type': "fire"},
        {'name': "Crystal Orb", 'power': 85, 'type': "water"},
    ]
    mages = [
        {'name': "Fire Staff", 'power': 10, 'element': "fire"},
        {'name': "Crystal Orb", 'power': 3, 'element': "water"},
    ]
    spells = ["fireball", "heal", "shield"]
    mages
    print("\nTesting artifact sorter...")
    results = artifact_sorter(artifacts)
    print(f"{results[0]['name']} ({results[0]['power']} power) comes "
          f"before {results[1]['name']} ({results[1]['power']} power)")

    print("\nTesting spell transformer...")
    results = spell_transformer(spells)
    for result in results:
        print(result, end=" ")
    print("")


if __name__ == "__main__":
    main()
