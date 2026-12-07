# -*- coding: utf-8 -*-
"""
Задание 15.1b

Проверить работу функции get_ip_from_cfg из задания 15.1a
на конфигурации config_r2.txt.

Обратите внимание, что на интерфейсе e0/1 назначены два IP-адреса:
interface Ethernet0/1
 ip address 10.255.2.2 255.255.255.0
 ip address 10.254.2.2 255.255.255.0 secondary

А в словаре, который возвращает функция get_ip_from_cfg, интерфейсу Ethernet0/1
соответствует только один из них.

Скопировать функцию get_ip_from_cfg из задания 15.1a и переделать ее таким
образом, чтобы в значении словаря она возвращала список кортежей
для каждого интерфейса.
Если на интерфейсе назначен только один адрес, в списке будет один кортеж.
Если же на интерфейсе настроены несколько IP-адресов, то в списке будет
несколько кортежей. Ключом остается имя интерфейса.

Проверьте функцию на конфигурации config_r2.txt и убедитесь, что интерфейсу
Ethernet0/1 соответствует список из двух кортежей.

Обратите внимание, что в данном случае, можно не проверять корректность
IP-адреса, диапазоны адресов и так далее, так как обрабатывается вывод команды,
а не ввод пользователя.

"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re


def get_ip_from_cfg(filename):  # объявляем функцию get_ip_from_cfg
    result = {}  # создаем словарь result
    regex = (  # создаем кортеж regex
        r"^interface (?P<intf>\S+)"  # выполняем эту строку
        r"|address (?P<ip>\S+) (?P<mask>\S+)"  # выполняем эту строку
    )  # выполняем эту строку

    with open(filename) as f:  # открываем файл
        for line in f:  # перебираем элементы
            match = re.search(regex, line)  # вызываем re.search и сохраняем результат в match
            if match:  # проверяем условие
                if match.lastgroup == "intf":  # проверяем условие
                    intf = match.group(match.lastgroup)  # вызываем match.group и сохраняем результат в intf
                elif match.lastgroup == "mask":  # проверяем дополнительное условие
                    result.setdefault(intf, [])  # вызываем result.setdefault
                    result[intf].append(match.group("ip", "mask"))  # выполняем эту строку
    return result  # возвращаем результат


# second version

def get_ip_from_cfg(filename):  # объявляем функцию get_ip_from_cfg
    result = {}  # создаем словарь result
    with open(filename) as f:  # открываем файл
        # first we select pieces of the configuration
        match = re.finditer(  # вызываем re.finditer и сохраняем результат в match
            "interface (\S+)\n"  # выполняем эту строку
            "(?: .*\n)*"  # выполняем эту строку
            " ip address \S+ \S+\n"  # выполняем эту строку
            "( ip address \S+ \S+ secondary\n)*",  # передаем очередной элемент
            f.read(),  # вызываем f.read
        )  # выполняем эту строку
        # then in these parts we find all the IP addresses
        for m in match:  # перебираем элементы
            result[m.group(1)] = re.findall("ip address (\S+) (\S+)", m.group())  # вызываем re.findall и сохраняем результат в result
    return result  # возвращаем результат
