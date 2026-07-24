from functools import reduce, partial, lru_cache, singledispatch
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operations: dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": lambda x, y: max(x, y),
        "min": lambda x, y: min(x, y)
    }

    if operation not in operations:
        raise ValueError("Unknown operation")

    return reduce(operations[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[[int, str, str], str]
) -> dict[str, Callable[[str], str]]:

    fire_enchantment: Callable[[str], str] = partial(
        base_enchantment,
        50,
        "fire"
    )

    ice_enchantment: Callable[[str], str] = partial(
        base_enchantment,
        50,
        "ice"
    )

    lightning_enchantment: Callable[[str], str] = partial(
        base_enchantment,
        50,
        "lightning"
    )

    return {
        "fire": fire_enchantment,
        "ice": ice_enchantment,
        "lightning": lightning_enchantment
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n

    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def spell_system(spell: Any) -> str:
        return "Unknown spell type"

    @spell_system.register
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @spell_system.register
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @spell_system.register
    def _(spell: list[str]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return spell_system


def base_enchantment(
    power: int,
    element: str,
    target: str
) -> str:
    return (
        f"{element.capitalize()} enchantment "
        f"hits {target} with {power} power"
    )


def main() -> None:
    print("Testing spell reducer...")

    spells = [10, 20, 30, 40]

    print("Sum:", spell_reducer(spells, "add"))
    print("Product:", spell_reducer(spells, "multiply"))
    print("Max:", spell_reducer(spells, "max"))
    print("Min:", spell_reducer(spells, "min"))

    print()

    print("Testing partial enchanter...")

    enchantments = partial_enchanter(base_enchantment)

    print(enchantments["fire"]("Sword"))
    print(enchantments["ice"]("Shield"))
    print(enchantments["lightning"]("Staff"))

    print()

    print("Testing memoized fibonacci...")

    print("Fib(0):", memoized_fibonacci(0))
    print("Fib(1):", memoized_fibonacci(1))
    print("Fib(10):", memoized_fibonacci(10))
    print("Fib(15):", memoized_fibonacci(15))

    print()

    print("Testing spell dispatcher...")

    dispatcher = spell_dispatcher()

    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher(["fireball", "heal", "shield"]))
    print(dispatcher(3))


if __name__ == "__main__":
    main()
