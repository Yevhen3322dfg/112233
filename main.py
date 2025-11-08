import colorama
from colorama import Fore, Back, Style
import inspect

# 1. Ініціалізація бібліотеки
colorama.init()

# 2. Інтроспекція
print("Модуль:", colorama.__name__)
print("Доступні атрибути:", dir(colorama))

# 3. Аналіз ключових класів
for cls in [Fore, Back, Style]:
    print(f"\n=== {cls.__name__} ===")
    print(inspect.getmembers(cls))

# 4. Демонстрація роботи
print(Fore.RED + "Червоний текст")
print(Back.YELLOW + "Текст на жовтому фоні")
print(Style.BRIGHT + "Яскравий текст" + Style.RESET_ALL)

# 5. Деініціалізація
colorama.deinit()

