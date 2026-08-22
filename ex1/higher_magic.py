from collections.abc import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str]
) -> Callable[[str, int], tuple[str, str]]:
    def combined(targ: str, pwr: int) -> tuple[str, str]:
        return (
            spell1(targ, pwr),
            spell2(targ, pwr))
    return combined


def power_amplifier(
    spell: Callable[[str, int], str],
    multiplier: int
) -> Callable[[str, int], str]:
    def amplified(targ: str, pwr: int) -> str:
        return spell(targ, pwr * multiplier)
    return amplified


def conditional_caster(
    cond: Callable[[str, int], bool],
    spell: Callable[[str, int], str]
) -> Callable[[str, int], str]:
    def caster(targ: str, pwr: int) -> str:
        if cond(targ, pwr):
            return spell(targ, pwr)
        return "Spell fizzled"
    return caster


def spell_sequence(
    spells: list[Callable[[str, int], str]]
) -> Callable[[str, int], list[str]]:
    def sequence(targ: str, pwr: int) -> list[str]:
        return [
            spell(targ, pwr)
            for spell in spells
        ]
    return sequence


def fireball(targ: str, pwr: int) -> str:
    return f"Fireball hits {targ} for {pwr} number of damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


def enough_power(target: str, power: int) -> bool:
    return power >= 20


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(combined("Dragon", 10), "\n")
    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print("Original :", fireball("Dragon", 10))
    print("Amplified:", mega_fireball("Dragon", 10), "\n")
    print("Testing conditional caster...")
    safe_fireball = conditional_caster(enough_power, fireball)
    print(safe_fireball("Dragon", 10))
    print(safe_fireball("Dragon", 25), "\n")
    print("Testing spell sequence...")
    combo = spell_sequence([fireball, heal, lightning])
    for result in combo("Dragon", 15):
        print(result)


if __name__ == "__main__":
    main()
