# -*- coding: utf-8 -*-
"""
Задание 12.3

Создать функцию print_ip_table, которая отображает таблицу доступных
и недоступных IP-адресов.

Функция ожидает как аргументы два списка:
* список доступных IP-адресов
* список недоступных IP-адресов

Результат работы функции - вывод на стандартный поток вывода таблицы вида:

Reachable    Unreachable
-----------  -------------
10.1.1.1     10.1.1.7
10.1.1.2     10.1.1.8
             10.1.1.9

"""

# ===== Решение =====

from itertools import zip_longest

from tabulate import tabulate


def print_ip_table(reach_ip, unreach_ip):
    rows = list(zip_longest(reach_ip, unreach_ip, fillvalue=""))
    print(tabulate(rows, headers=["Reachable", "Unreachable"]))


print_ip_table(
    ["10.1.1.1", "10.1.1.2"],
    ["10.1.1.7", "10.1.1.8", "10.1.1.9"],
)
