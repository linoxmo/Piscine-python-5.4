from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int):
        return (
            spell1(target, power),
            spell2(target, power)
        )

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int):
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(target: str, power: int):
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int):
        return [spell(target, power) for spell in spells]

    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Ligtning strikes {target} for {power} damage"


def enough_power(target: str, power: int) -> bool:
    return power >= 20


if __name__ == '__main__':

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
    combo = spell_sequence([fireball, heal, lightning])
    for result in combo("Dragon", 15):
        print(result)
