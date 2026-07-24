from collections.abc import Callable


Spell = Callable[[str, int], str]
Condition = Callable[[str, int], bool]


def spell_combiner(
    spell1: Spell,
    spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:

    def combined(target: str, power: int) -> tuple[str, str]:
        return (
            spell1(target, power),
            spell2(target, power)
        )

    return combined


def power_amplifier(
    base_spell: Spell,
    multiplier: int
) -> Spell:

    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(
    condition: Condition,
    spell: Spell
) -> Spell:

    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)

        return "Spell fizzled"

    return caster


def spell_sequence(
    spells: list[Spell]
) -> Callable[[str, int], list[str]]:

    def sequence(target: str, power: int) -> list[str]:
        return [
            spell(target, power)
            for spell in spells
        ]

    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


def enough_power(target: str, power: int) -> bool:
    return power >= 20


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(combined("Dragon", 10))
    print()

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)

    print("Original :", fireball("Dragon", 10))
    print("Amplified:", mega_fireball("Dragon", 10))

    print()

    print("Testing conditional caster...")
    safe_fireball = conditional_caster(enough_power, fireball)

    print(safe_fireball("Dragon", 10))
    print(safe_fireball("Dragon", 25))

    print()

    print("Testing spell sequence...")
    combo = spell_sequence(
        [fireball, heal, lightning]
    )

    for result in combo("Dragon", 15):
        print(result)


if __name__ == "__main__":
    main()
