import alchemy


print("\n=== Sacred Scroll Mastery ===\n")
print("Testing direct module access:")
mssg = ["alchemy.elements.create_fire():", "alchemy.elements.create_water():",
        "alchemy.elements.create_earth():", "alchemy.elements.create_air():"]
fct = [alchemy.elements.create_fire(), alchemy.elements.create_water(),
       alchemy.elements.create_earth(), alchemy.elements.create_air()]
i = 0
while i < len(fct):
    print(mssg[i], fct[i])
    i += 1
print("\nTesting package-level access (controlled by __init__.py):")
new_fct = [alchemy.create_fire(), alchemy.create_water()]
new_mssg = ["alchemy.create_fire():", "alchemy.create_water():"]
i = 0
while i < len(new_fct):
    print(new_mssg[i], new_fct[i])
    i += 1
try:
    print("alchemy.create_earth():", end="")
    print(alchemy.create_earth())
except AttributeError:
    print(" AttributeError - not exposed")
try:
    print("alchemy.create_air():", end="")
    print(alchemy.create_air())
except AttributeError:
    print(" AttributeError - not exposed")
print("\nPackage metadata:")
print("Version:", alchemy.__version__)
print("Author:", alchemy.__author__)
