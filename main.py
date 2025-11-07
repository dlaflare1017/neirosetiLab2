# Класс 1-го уровня
class Army:
    def __init__(self, type_of_troops, size, armament):
        """
        type_of_troops — вид войск (строка)
        size — численность (в тысячах человек)
        armament — вооружённость (баллы, число)
        """
        self.type_of_troops = type_of_troops
        self.size = size
        self.armament = armament

    def quality(self):
        """Вычисляет качество армии Q по формуле"""
        Q = 0.3 * self.size + 0.7 * self.armament
        return Q

    def display_info(self):
        """Выводит информацию об армии"""
        print("\n--- Информация об армии 1-го уровня ---")
        print(f"Вид войск: {self.type_of_troops}")
        print(f"Численность (тыс. человек): {self.size}")
        print(f"Вооружённость (баллы): {self.armament}")
        print(f"Качество (Q): {self.quality():.2f}")


# Класс 2-го уровня (потомок)
class ExperiencedArmy(Army):
    def __init__(self, type_of_troops, size, armament, experience):
        """
        experience — опыт (число месяцев, в течение которых армия вела боевые действия)
        """
        super().__init__(type_of_troops, size, armament)
        self.experience = experience

    def quality(self):
        """Переопределяет метод: вычисляет Qp по формуле"""
        Q = 0.3 * self.size + 0.7 * self.armament
        Qp = Q * (self.experience + 1)
        return Qp

    def display_info(self):
        """Выводит информацию об армии с учётом опыта"""
        print("\n--- Информация об армии 2-го уровня ---")
        print(f"Вид войск: {self.type_of_troops}")
        print(f"Численность (тыс. человек): {self.size}")
        print(f"Вооружённость (баллы): {self.armament}")
        print(f"Опыт (мес.): {self.experience}")
        print(f"Качество с опытом (Qp): {self.quality():.2f}")


# Демонстрация работы
if __name__ == "__main__":
    print("=== Создание армии 1-го уровня ===")
    type1 = input("Введите вид войск: ")
    size1 = float(input("Введите численность (в тыс. человек): "))
    armament1 = float(input("Введите вооружённость (в баллах): "))
    army1 = Army(type1, size1, armament1)
    army1.display_info()

    print("\n=== Создание армии 2-го уровня ===")
    type2 = input("Введите вид войск: ")
    size2 = float(input("Введите численность (в тыс. человек): "))
    armament2 = float(input("Введите вооружённость (в баллах): "))
    experience2 = int(input("Введите опыт (число месяцев боевых действий): "))
    army2 = ExperiencedArmy(type2, size2, armament2, experience2)
    army2.display_info()
