# -*- coding: utf-8 -*-
"""
Задание 21.3

Создать функцию parse_command_dynamic.

Параметры функции:
* command_output - вывод команды (строка)
* attributes_dict - словарь атрибутов, в котором находятся такие пары ключ-значение:
 * 'Command': команда
 * 'Vendor': вендор
* index_file - имя файла, где хранится соответствие между командами и шаблонами.
  Значение по умолчанию - "index"
* templ_path - каталог, где хранятся шаблоны. Значение по умолчанию - "templates"

Функция должна возвращать список словарей с результатами обработки
вывода команды (как в задании 21.1a):
* ключи - имена переменных в шаблоне TextFSM
* значения - части вывода, которые соответствуют переменным

Проверить работу функции на примере вывода команды sh ip int br.
"""

# -*- coding: utf-8 -*-

from textfsm import clitable  # импортируем нужные имена из модуля textfsm
from pprint import pprint  # импортируем нужные имена из модуля pprint


def parse_command_dynamic(  # объявляем функцию parse_command_dynamic
    command_output, attributes_dict, index_file="index", templ_path="templates"  # выполняем эту строку
):  # выполняем эту строку

    cli_table = clitable.CliTable(index_file, templ_path)  # вызываем clitable.CliTable и сохраняем результат в cli_table
    cli_table.ParseCmd(command_output, attributes_dict)  # вызываем cli_table.ParseCmd
    return [dict(zip(cli_table.header, row)) for row in cli_table]  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    attributes = {"Command": "show ip int br", "Vendor": "cisco_ios"}  # создаем словарь attributes
    with open("output/sh_ip_int_br.txt") as f:  # открываем файл
        command_output = f.read()  # вызываем f.read и сохраняем результат в command_output
    result = parse_command_dynamic(command_output, attributes)  # вызываем parse_command_dynamic и сохраняем результат в result
    pprint(result, width=100)  # вызываем pprint
