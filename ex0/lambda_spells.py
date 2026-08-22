from typing import Any


def artifact_sorter(art: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        artifacts,
        key=lambda s: s["power"],
        reverse=True
    )


def power_filter(
    mages: list[dict[str, Any]],
    min_power: int
) -> list[dict[str, Any]]:
    return list(
        filter(
            lambda s: s["power"] >= min_power,
            mages
        )
    )


def spell_transformer(spells: list[str]) -> list[str]:
    return list(
        map(
            lambda spell: "* " + spell + " *",
            spells
        )
    )


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, int | float]:
    max_power = max(
        mages,
        key=lambda mage: mage["power"]
    )["power"]
    min_power = min(
        mages,
        key=lambda mage: mage["power"]
    )["power"]
    avg = round(
        sum(
            map(
                lambda mage: mage["power"],
                mages
            )
        ) / len(mages),
        2
    )

    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg
    }


if __name__ == '__main__':

    artifacts = [
        {"name": "Excalibur", "power": 95, "type": "Sword"},
        {"name": "Phoenix Feather", "power": 72, "type": "Relic"},
        {"name": "Shadow Dagger", "power": 64, "type": "Dagger"},
        {"name": "Dragon Shield", "power": 88, "type": "Shield"},
        {"name": "Crystal Wand", "power": 79, "type": "Wand"},
        {"name": "Titan Hammer", "power": 91, "type": "Hammer"},
    ]

    mages = [
        {"name": "Dumbledore", "power": 100, "element": "fire"},
        {"name": "Harry Potter", "power": 60, "element": "Choosen_One"},
        {"name": "Golderoy Lockhear", "power": 1, "Element": "Lies"},
        {"name": "Severus Rogue", "power": 80, "Element": "Dark Magic"}
    ]
    spells = ["Fireball", "Ice Storm", "Heal"]

    print("Test artifact_sorter function : ",  artifact_sorter(artifacts))
    print("Test power_filter function : ", power_filter(mages, 60))
    print("Test spell_transformer : ", spell_transformer(spells))
    print("Test mage_stats : ", mage_stats(mages))
