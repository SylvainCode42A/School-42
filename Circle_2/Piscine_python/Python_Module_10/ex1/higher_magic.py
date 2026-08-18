def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combined(*args: callable, **kwargs: callable):
        return (spell1(*args, **kwargs), spell2(*args, **kwargs))
    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplified(*args: callable, **kwargs: callable):
        return base_spell(*args, **kwargs) * multiplier
    return amplified


def conditional_caster(condition: callable, spell: callable) -> callable:
    def caster(*args: callable, **kwargs: callable):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[callable]) -> callable:
    def sequence(*args: callable, **kwargs: callable):
        return [spell(*args, **kwargs) for spell in spells]
    return sequence


if __name__ == "__main__":

    def fireball(x):
        return f"Fireball hits {x}"

    def heal(x):
        return f"Heals {x}"

    combined = spell_combiner(fireball, heal)
    print(combined("Dragon"))

    def damage(x):
        return x * 2

    mega = power_amplifier(damage, 3)
    print(mega(10))

    def is_strong(x):
        return x > 5

    safe_spell = conditional_caster(is_strong, damage)
    print(safe_spell(10))
    print(safe_spell(2))

    seq = spell_sequence([fireball, heal])
    print(seq("Dragon"))
