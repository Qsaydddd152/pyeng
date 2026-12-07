# -*- coding: utf-8 -*-
"""
Задание 15.4

Создать функцию get_ints_without_description, которая ожидает как аргумент
имя файла, в котором находится конфигурация устройства.

Функция должна обрабатывать конфигурацию и возвращать список имен интерфейсов,
на которых нет описания (команды description).

Пример итогового списка:
["Loopback0", "Tunnel0", "Ethernet0/1", "Ethernet0/3.100", "Ethernet1/0"]

Пример интерфейса с описанием:
interface Ethernet0/2
 description To P_r9 Ethernet0/2
 ip address 10.0.19.1 255.255.255.0
 mpls traffic-eng tunnels
 ip rsvp bandwidth

Интерфейс без описания:
interface Loopback0
 ip address 10.1.1.1 255.255.255.255

Проверить работу функции на примере файла config_r1.txt.
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re


def get_ints_without_description(config):  # объявляем функцию get_ints_without_description
    regex = re.compile(r"!\ninterface (?P<intf>\S+)\n"  # вызываем re.compile и сохраняем результат в regex
                       r"(?P<descr> description \S+)?")  # выполняем эту строку
    with open(config) as src:  # открываем файл
        match = regex.finditer(src.read())  # вызываем regex.finditer и сохраняем результат в match
        result = [m.group('intf') for m in match if m.lastgroup == 'intf']  # создаем список result
        return result  # возвращаем результат


def get_ints_without_description(filename):  # объявляем функцию get_ints_without_description
    result_list = []  # создаем список result_list
    regex = r"^interface (?P<intf>\S+)|^ description (.+)\n"  # сохраняем значение в regex
    with open(filename) as f:  # открываем файл
        for line in f:  # перебираем элементы
            match_line = re.search(regex, line)  # вызываем re.search и сохраняем результат в match_line
            if match_line:  # проверяем условие
                if match_line.lastgroup == "intf":  # проверяем условие
                    intf = match_line.group("intf")  # вызываем match_line.group и сохраняем результат в intf
                    result_list.append(intf)  # добавляем элемент в список result_list
                else:  # иначе выполняем эту ветку
                    result_list.remove(intf)  # вызываем result_list.remove
    return result_list  # возвращаем результат
