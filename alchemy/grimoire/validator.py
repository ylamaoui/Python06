def validate_ingredients(ingredients: str) -> str:
    if ("fire" not in ingredients and "water" not in ingredients
            and "earth" not in ingredients and "air" not in ingredients):
        return (f"{ingredients} - INVALID")
    return (f"{ingredients} - VALID")
