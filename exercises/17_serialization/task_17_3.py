# -*- coding: utf-8 -*-
"""
Задание 17.3

Создать функцию parse_sh_cdp_neighbors, которая обрабатывает
вывод команды show cdp neighbors.

Функция ожидает, как аргумент, вывод команды одной строкой (не имя файла).
Функция должна возвращать словарь, который описывает соединения между устройствами.

Например, если как аргумент был передан такой вывод:
R4>show cdp neighbors

Device ID    Local Intrfce   Holdtme     Capability       Platform    Port ID
R5           Fa 0/1          122           R S I           2811       Fa 0/1
R6           Fa 0/2          143           R S I           2811       Fa 0/0

Функция должна вернуть такой словарь:
{'R4': {'Fa 0/1': {'R5': 'Fa 0/1'},
        'Fa 0/2': {'R6': 'Fa 0/0'}}}

Интерфейсы должны быть записаны с пробелом. То есть, так Fa 0/0, а не так Fa0/0.


Проверить работу функции на содержимом файла sh_cdp_n_sw1.txt
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re


def parse_sh_cdp_neighbors(command_output):  # объявляем функцию parse_sh_cdp_neighbors
    regex = re.compile(  # вызываем re.compile и сохраняем результат в regex
        r"(?P<r_dev>\w+)  +(?P<l_intf>\S+ \S+)"  # выполняем эту строку
        r"  +\d+  +[\w ]+  +\S+ +(?P<r_intf>\S+ \S+)"  # выполняем эту строку
    )  # выполняем эту строку
    connect_dict = {}  # создаем словарь connect_dict
    l_dev = re.search(r"(\S+)[>#]", command_output).group(1)  # вызываем re.search и сохраняем результат в l_dev
    connect_dict[l_dev] = {}  # создаем словарь connect_dict
    for match in regex.finditer(command_output):  # перебираем элементы
        r_dev, l_intf, r_intf = match.group("r_dev", "l_intf", "r_intf")  # выполняем эту строку
        connect_dict[l_dev][l_intf] = {r_dev: r_intf}  # выполняем эту строку
    return connect_dict  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("sh_cdp_n_sw1.txt") as f:  # открываем файл
        print(parse_sh_cdp_neighbors(f.read()))  # выводим результат
