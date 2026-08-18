from functools import wraps
import time


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        spell_name = args[1] if len(args) > 1 else "spell"
        print(f"Casting {spell_name}...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Spell completed in {end - start:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            power = kwargs.get("power", args[2] if len(args) > 2 else 0)
            if power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Spell failed, retrying... (attempt {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3 and all(c.isalpha() or c == " " for c in name):
            return True
        return False

    @retry_spell(max_attempts=3)
    @spell_timer
    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        if power < 10:
            raise ValueError("Not enough power!")
        time.sleep(0.1)
        return f"Successfully cast {spell_name.capitalize()} with {power} power"


def main():
    Mage = MageGuild()
    print("\nTesting spell timer...")
    print(Mage.cast_spell("fireball", 15))
    print("\nTesting MageGuild...")
    print(Mage.validate_mage_name("Player"))
    print(Mage.validate_mage_name("Ok"))
    print(Mage.cast_spell("Lightning", 15))
    print(Mage.cast_spell("Ice shard", 5))


if __name__ == "__main__":
    main()
