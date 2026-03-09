import alchemy.grimoire


print("\n=== Circular Curse Breaking ===\n")
print("Testing ingredient validation:")
ingredients = ["fire air", "dragon scales"]
for ingredient in ingredients:
    print(f"validate_ingredients(\"{ingredient}\"):",
          alchemy.grimoire.validate_ingredients(ingredient))
print("\nTesting spell recording with validation:")
print("record_spell(\"Fireball\", \"fire air\"):",
      alchemy.grimoire.record_spell("Fireball", "fire air"))
print("record_spell(\"Dark Magic\", \"shadow\"):",
      alchemy.grimoire.record_spell("Dark Magic", "shadow"))
print("\nTesting late import technique:")
print("record_spell(\"Lightning\", \"air\"):",
      alchemy.grimoire.record_spell("Lightning", "air"))
print("\nCircular dependency curse avoided using late imports!")
print("All spells processed safely!")
