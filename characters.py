
import random


class Character:
    def __init__(self, name, weapon):
        self.name = name
        self.weapon = weapon
        self.hp = len(name) + 10

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage

        if self.hp < 0:
            self.hp = 0


class Hero(Character):
    def __init__(self, name, weapon):
        super().__init__(name, weapon)

    def attack(self, other):
        damage = random.randint(0, len(self.weapon))

        if damage == 0:
            print(f"{other.name} dodges!")
        else:
            if damage > other.hp:
                print("CRITICAL HIT!")

            other.take_damage(damage)
            print(f"{self.name} deals {damage} damage.")

        if random.randint(0, 3) == 1:
            self.hp += 2
            print(f"{self.name} restores 2 HP!")


class Villain(Character):
    def __init__(self, name, weapon):
        super().__init__(name, weapon)

    def attack(self, other):
        damage = random.randint(0, len(self.weapon) + 3)

        if self.hp < 5:
            damage *= 2

        if damage == 0:
            print(f"{other.name} dodges!")
        else:
            if damage > other.hp:
                print("CRITICAL HIT!")

            other.take_damage(damage)
            print(f"{self.name} deals {damage} damage.")
