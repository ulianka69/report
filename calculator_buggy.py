import json
import os
from datetime import datetime


class Calculator:

    def __init__(self):
        self.history = []
        self.memory = 0
        self.load_history()

    def add(self, a, b):
        result = a + b
        self._add_to_history(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self._add_to_history(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        self._add_to_history(f"{a} * {b} = {result}")
        return result

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Ошибка: деление на ноль!")
        result = a / b
        self._add_to_history(f"{a} / {b} = {result}")
        return result

    def power(self, a, b):
        result = a ** b
        self._add_to_history(f"{a} ^ {b} = {result}")
        return result

    def sqrt(self, a):
        if a < 0:
            raise ValueError("Ошибка: корень из отрицательного числа!")
        result = a ** 0.5
        self._add_to_history(f"√{a} = {result}")
        return result

    def percent(self, number, percent):
        result = number * percent / 100
        self._add_to_history(f"{percent}% от {number} = {result}")
        return result

    def memory_save(self, value):
        self.memory = value
        self._add_to_history(f"[ПАМЯТЬ] Сохранено: {value}")

    def memory_recall(self):
        self._add_to_history(f"[ПАМЯТЬ] Извлечено: {self.memory}")
        return self.memory

    def memory_clear(self):
        self.memory = 0
        self._add_to_history("[ПАМЯТЬ] Очищена")

    def _add_to_history(self, entry):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append({"timestamp": timestamp, "operation": entry})
        self.save_history()

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history = []
        self.save_history()
        print("История очищена")

    def save_history(self):
        with open("calculator_history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def load_history(self):
        if os.path.exists("calculator_history.json"):
            try:
                with open("calculator_history.json", "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except:
                self.history = []


def main():
    calc = Calculator()

    print("=" * 50)
    print("      КАЛЬКУЛЯТОР С ИСТОРИЕЙ v1.1")
    print("      (с функцией процентов - BETA)")
    print("=" * 50)
    print("Команды:")
    print("  +  - сложение        -  - вычитание")
    print("  *  - умножение       /  - деление")
    print("  ^  - степень         sqrt - корень")
    print("  percent - процент от числа (ВНИМАНИЕ:可能有错误!)")
    print("  mem_save - в память  mem_recall - из памяти")
    print("  mem_clear - очистить память")
    print("  history - показать историю")
    print("  clear_history - очистить историю")
    print("  exit - выход")
    print("=" * 50)

    while True:
        try:
            command = input("\nВведите команду: ").strip().lower()

            if command == "exit":
                print("До свидания!")
                break

            elif command == "history":
                history = calc.get_history()
                if not history:
                    print("История пуста")
                else:
                    print("\n--- ИСТОРИЯ ВЫЧИСЛЕНИЙ ---")
                    for i, entry in enumerate(history[-10:], 1):
                        print(f"{i}. [{entry['timestamp']}] {entry['operation']}")
                continue

            elif command == "clear_history":
                calc.clear_history()
                continue

            elif command == "mem_save":
                value = float(input("Введите значение для сохранения в память: "))
                calc.memory_save(value)
                print(f"Значение {value} сохранено в памяти")
                continue

            elif command == "mem_recall":
                value = calc.memory_recall()
                print(f"Значение из памяти: {value}")
                continue

            elif command == "mem_clear":
                calc.memory_clear()
                print("Память очищена")
                continue

            elif command == "sqrt":
                a = float(input("Введите число: "))
                result = calc.sqrt(a)
                print(f"Результат: {result}")

            elif command == "percent":
                number = float(input("Введите число: "))
                percent = float(input("Введите процент: "))
                result = calc.percent(number, percent)
                print(f"Результат: {percent}% от {number} = {result}")

            else:
                if command not in ['+', '-', '*', '/', '^']:
                    print("Неизвестная команда!")
                    continue

                a = float(input("Введите первое число: "))
                b = float(input("Введите второе число: "))

                if command == '+':
                    result = calc.add(a, b)
                elif command == '-':
                    result = calc.subtract(a, b)
                elif command == '*':
                    result = calc.multiply(a, b)
                elif command == '/':
                    result = calc.divide(a, b)
                elif command == '^':
                    result = calc.power(a, b)
                else:
                    continue

                print(f"Результат: {result}")

        except ValueError as e:
            print(f"ОШИБКА: {e}")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    main()