# -*- coding: utf-8 -*-
"""
Задание 15.5

Создать функцию generate_description_from_cdp, которая ожидает как аргумент
имя файла, в котором находится вывод команды show cdp neighbors.

Функция должна обрабатывать вывод команды show cdp neighbors и генерировать
на основании вывода команды описание для интерфейсов.

Например, если у R1 такой вывод команды:
R1>show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW1              Eth 0/0           140          S I      WS-C3750-  Eth 0/1

Для интерфейса Eth 0/0 надо сгенерировать такое описание
description Connected to SW1 port Eth 0/1

Функция должна возвращать словарь, в котором ключи - имена интерфейсов,
а значения - команда задающая описание интерфейса:
'Eth 0/0': 'description Connected to SW1 port Eth 0/1'


Проверить работу функции на файле sh_cdp_n_sw1.txt.
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re


def generate_description_from_cdp(sh_cdp_filename):  # объявляем функцию generate_description_from_cdp
    regex = re.compile(  # вызываем re.compile и сохраняем результат в regex
        r"(?P<r_dev>\w+)  +(?P<l_intf>\S+ \S+)"  # выполняем эту строку
        r"  +\d+  +[\w ]+  +\S+ +(?P<r_intf>\S+ \S+)"  # выполняем эту строку
    )  # выполняем эту строку
    description = "description Connected to {} port {}"  # формируем строку и сохраняем в description
    intf_desc_map = {}  # создаем словарь intf_desc_map
    with open(sh_cdp_filename) as f:  # открываем файл
        for match in regex.finditer(f.read()):  # перебираем элементы
            r_dev, l_intf, r_intf = match.group("r_dev", "l_intf", "r_intf")  # выполняем эту строку
            intf_desc_map[l_intf] = description.format(r_dev, r_intf)  # вызываем description.format и сохраняем результат в intf_desc_map
    return intf_desc_map  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    print(generate_description_from_cdp("sh_cdp_n_sw1.txt"))  # выводим результат
