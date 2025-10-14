import random

class Human:
    def __init__(self, name, hp, mp, agility, strength, intelligence):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.mp = mp
        self.max_mp = mp
        self.agility = agility
        self.strength = strength
        self.intelligence = intelligence

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, dmg):
        if random.randint(1, 100) <= self.agility:
            print(f"{self.name} уклоняется от атаки!")
            return
        self.hp = max(0, self.hp - dmg)

    def restore_mp(self, amount):
        if self.is_alive():
            self.mp = min(self.max_mp, self.mp + amount)


class Warrior(Human):
    def __init__(self):
        super().__init__("Warrior of Light", hp=120, mp=30, agility=15, strength=25, intelligence=10)
        self.base_dmg = 25

    def attack(self, boss):
        if not self.is_alive():
            return
        dmg = self.base_dmg + self.strength // 2
        boss.take_damage(dmg)
        print(f"{self.name} атакует мечом ({dmg} урона). У {boss.name} осталось {boss.hp} HP.")


class Healer(Human):
    def __init__(self):
        super().__init__("Doc", hp=80, mp=60, agility=20, strength=10, intelligence=25)

    def heal_all(self, heroes):
        if not self.is_alive():
            print(f"{self.name} не может лечить — он мёртв.")
            return
        if self.mp < 20:
            print(f"{self.name} не хватает MP для лечения!")
            return

        self.mp -= 20
        print(f"{self.name} использует массовое лечение (−20 MP).")
        for hero in heroes:
            if hero.is_alive():
                heal = min(15 + self.intelligence // 2, hero.max_hp - hero.hp)
                hero.hp += heal
                print(f"{hero.name} восстановил {heal} HP (теперь {hero.hp}/{hero.max_hp})")


class Mage(Human):
    def __init__(self):
        super().__init__("Zacharius", hp=90, mp=80, agility=25, strength=15, intelligence=30)
        self.base_dmg = 30

    def attack(self, boss):
        if not self.is_alive():
            return
        if self.mp < 15:
            print(f"{self.name} не хватает MP для заклинания!")
            return

        self.mp -= 15
        dmg = self.base_dmg + self.strength + self.intelligence + random.randint(-5, 10)
        boss.take_damage(dmg)
        print(f"{self.name} выпускает заклинание ({dmg} урона, −15 MP). У {boss.name} осталось {boss.hp} HP.")


class KaiserDragon:
    def __init__(self):
        self.name = "Kaiser Dragon"
        self.hp = 250
        self.dmg = 35

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, dmg):
        self.hp = max(0, self.hp - dmg)

    def attack(self, heroes):
        alive_heroes = [h for h in heroes if h.is_alive()]
        if not alive_heroes:
            return
        target = random.choice(alive_heroes)
        print(f"{self.name} атакует {target.name}!")
        target.take_damage(self.dmg)
        print(f"У {target.name} осталось {target.hp} HP.")


def main():
    warrior = Warrior()
    healer = Healer()
    mage = Mage()
    dragon = KaiserDragon()

    heroes = [warrior, healer, mage]

    while dragon.is_alive() and any(h.is_alive() for h in heroes):
        print(f"\n{dragon.name}: {dragon.hp} HP")
        for h in heroes:
            print(f"{h.name}: HP {h.hp}/{h.max_hp} | MP {h.mp}/{h.max_mp} | Ловкость {h.agility}% | Сила {h.strength} | Интеллект {h.intelligence}")
        print("\n1. Warrior of Light атакует")
        print("2. Doc лечит всех героев")
        print("3. Zacharius атакует")
        act = input("Ваш выбор: ")
        if act == "1" and warrior.is_alive():
            warrior.attack(dragon)
        elif act == "2" and healer.is_alive():
            healer.heal_all(heroes)
        elif act == "3" and mage.is_alive():
            mage.attack(dragon)
        else:
            print("Недопустимое действие.")
        if dragon.is_alive():
            dragon.attack(heroes)
        for hero in heroes:
            hero.restore_mp(5)

    print("\nИгра окончена.")
    if dragon.is_alive():
        print(f"{dragon.name} победил.")
    else:
        print("Герои победили!")


if __name__ == "__main__":
    main()
