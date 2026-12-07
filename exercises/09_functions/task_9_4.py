# -*- coding: utf-8 -*-
"""
Задание 9.4

Проверить работу функции на примере файла config_sw1.txt
При обработке конфигурационного файла, надо игнорировать строки, которые начинаются
с '!', а также строки в которых содержатся слова из списка ignore.
Для проверки надо ли игнорировать строку, использовать функцию ignore_command.
Часть словаря, который должна возвращать функция (полный вывод можно посмотреть
в тесте test_task_9_4.py):
{
    "version 15.0": [],
    "service timestamps debug datetime msec": [],
    "service timestamps log datetime msec": [],
    "no service password-encryption": [],
    "hostname sw1": [],
    "interface FastEthernet0/0": [
        "switchport mode access",
        "switchport access vlan 10",
    ],
    "interface FastEthernet0/1": [
        "switchport trunk encapsulation dot1q",
        "switchport trunk allowed vlan 100,200",
        "switchport mode trunk",
    ],
    "interface FastEthernet0/2": [
        "switchport mode access",
        "switchport access vlan 20",
    ],
}
Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# Список слов, строки с которыми нужно пропускать
ignore = ["duplex", "alias", "configuration"]


# Функция проверяет наличие слов из списка ignore в команде
def ignore_command(command, ignore):
    """
    Функция проверяет содержится ли в команде слово из списка ignore.

    command - строка. Команда, которую надо проверить
    ignore - список. Список слов

    Возвращает
    * True, если в команде содержится слово из списка ignore
    * False - если нет
    """
    # По умолчанию считаем, что игнорировать команду не нужно
    ignore_status = False
    # Перебираем слова из списка ignore
    for word in ignore:
        # Проверяем, входит ли слово в команду
        if word in command:
            # Отмечаем, что команду нужно игнорировать
            ignore_status = True
    # Возвращаем результат проверки
    return ignore_status


# ===== Решение =====

# Функция преобразует конфигурацию в словарь команд по секциям
def convert_config_to_dict(config_filename):
    # Создаем пустой словарь для результата
    result = {}
    # Здесь храним название текущей секции
    current = None

    # Открываем конфигурационный файл для чтения
    with open(config_filename) as f:
        # Перебираем строки файла
        for line in f:
            # Удаляем пробелы и перевод строки справа
            line = line.rstrip()

            # Пропускаем пустые строки и строки с комментариями
            if not line or line.startswith("!"):
                # Переходим к следующей строке
                continue
            # Пропускаем строки со словами из списка ignore
            if ignore_command(line, ignore):
                # Переходим к следующей строке
                continue

            # Если строка не начинается с пробела, это новая секция
            if not line.startswith(" "):
                # Запоминаем название секции
                current = line
                # Создаем пустой список команд для секции
                result[current] = []
            # Если строка с отступом и секция уже началась
            elif current is not None:
                # Добавляем команду в список текущей секции
                result[current].append(line.strip())

    # Возвращаем словарь секций и команд
    return result


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Импортируем pprint для удобного вывода словаря
    from pprint import pprint

    # Выводим результат разбора файла config_sw1.txt
    pprint(convert_config_to_dict("config_sw1.txt"), width=100)
