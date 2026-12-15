
from characters import Hero, Villain
from file_utils import get_random_from_file


hero = Hero(
    get_random_from_file("data/heroes.txt"),
    get_random_from_file("data/weapons.txt")
)

villain = Villain(
    get_random_from_file("data/villains.txt"),
    get_random_from_file("data/weapons.txt")
)

print(f"Hero: {hero.name}, HP: {hero.hp}, Weapon: {hero.weapon}")
print(f"Villain: {villain.name}, HP: {villain.hp}, Weapon: {villain.weapon}")

while hero.is_alive() and villain.is_alive():
    hero.attack(villain)

    if villain.is_alive():
        villain.attack(hero)

    print(f"{hero.name} HP: {hero.hp}")
    print(f"{villain.name} HP: {villain.hp}")
    print("--------------------")

if hero.is_alive():
    print("Hero saves the day.")
else:
    print("Dark Side wins.")
