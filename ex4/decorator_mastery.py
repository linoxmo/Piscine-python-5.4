import time
from functools import wraps
from collections.abc import Callable
from typing import Any


def spell_timer(
    func: Callable[..., str]
) -> Callable[..., str]:

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> str:
        print(f"Casting {func.__name__}...")

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Spell completed in {end - start:.3f} seconds")

        return result

    return wrapper


def power_validator(
    min_power: int
) -> Callable[[Callable[..., str]], Callable[..., str]]:

    def decorator(
        func: Callable[..., str]
    ) -> Callable[..., str]:

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:

            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[-1]

            if power < min_power:
                return "Insufficient power for this spell"

            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(
    max_attempts: int
) -> Callable[[Callable[..., str]], Callable[..., str]]:

    def decorator(
        func: Callable[..., str]
    ) -> Callable[..., str]:

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )

            return (
                f"Spell casting failed after "
                f"{max_attempts} attempts"
            )

        return wrapper

    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(
            char.isalpha() or char == " "
            for char in name
        )

    @power_validator(10)
    def cast_spell(
        self,
        spell_name: str,
        power: int
    ) -> str:
        return (
            f"Successfully cast {spell_name} "
            f"with {power} power"
        )


@spell_timer
def fireball() -> str:
    time.sleep(0.1)
    return "Fireball cast!"


@retry_spell(3)
def unstable_spell() -> str:
    raise Exception("Spell failed")


def main() -> None:

    print("Testing spell timer...")
    result = fireball()
    print("Result:", result)

    print()

    print("Testing retrying spell...")
    print(unstable_spell())

    print()

    print("Testing MageGuild...")

    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("G1"))

    mage = MageGuild()

    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("Lightning", 5))


if __name__ == "__main__":
    main()
