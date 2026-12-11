from abc import ABC, abstractmethod

# --- Абстракция и Dependency Inversion (SOLID) ---
class Character(ABC):
    def __init__(self, name: str, health: int):
        self.name = name
        self._health = health  
        self.__level = 1       

    @property
    def level(self):
        return self.__level

    @abstractmethod
    def attack(self):
        pass

    def level_up(self):
        self.__level += 1
        print(f"{self.name} повысил уровень до {self.__level}!")

    def __str__(self):
        return f"{self.name} (Уровень: {self.__level})"

# --- Наследование и Single Responsibility (SOLID) ---
class Warrior(Character):
    def __init__(self, name: str, health: int, strength: int):
        super().__init__(name, health)
        self.strength = strength
        self._weapon = "Меч" 

    def attack(self):
        damage = self.strength * 2
        print(f"⚔️ {self.name} бьет {self._weapon}ом на {damage} урона!")

# --- Open/Closed (SOLID) ---
class Mage(Character):
    def __init__(self, name: str, health: int, mana: int):
        super().__init__(name, health)
        self.mana = mana

    def attack(self):
        damage = self.mana * 3
        print(f"🔮 {self.name} кастует заклинание на {damage} урона (Мана: {self.mana})!")

# --- Демонстрация работы ---
if __name__ == "__main__":
    print("=== Создание персонажей ===")
    warrior = Warrior("Артур", 100, 15)
    mage = Mage("Мерлин", 70, 20)

    print(f"Имя воина: {warrior.name}, Уровень: {warrior.level}")
    
    print("\n=== Битва ===")
    warrior.attack()
    mage.attack()

    print("\n=== Повышение уровня ===")
    warrior.level_up()
    mage.level_up()

    print("\n=== Список всех героев ===")
    heroes = [warrior, mage]
    for hero in heroes:
        print(f"Герой: {hero}") 
        hero.attack()
