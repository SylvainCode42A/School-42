def validate_ingredients(ingredients: str) -> str:
    valid_elem = ["fire", "water", "earth", "air"]

    words = ingredients.split()
    for w_ in words:
        if w_ not in valid_elem:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"
