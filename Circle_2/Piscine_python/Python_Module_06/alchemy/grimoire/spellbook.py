def record_spell(spell_name: str, ingredients: str) -> str:
    from alchemy.grimoire.validator import validate_ingredients

    return_str = validate_ingredients(ingredients)

    if "VALID" in return_str:
        return f"Spell recorded: {spell_name} ({return_str})"
    return f"Spell rejected: {spell_name} ({return_str})"
