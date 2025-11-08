import colorama
from colorama import Fore, Back, Style
import inspect


colorama.init()


print("Модуль:", colorama.__name__)
print("Доступні атрибути:", dir(colorama))


for cls in [Fore, Back, Style]:
    print(f"\n=== {cls.__name__} ===")
    print(inspect.getmembers(cls))


print(Fore.RED + "Червоний текст")
print(Back.YELLOW + "Текст на жовтому фоні")
print(Style.BRIGHT + "Яскравий текст" + Style.RESET_ALL)


colorama.deinit()

