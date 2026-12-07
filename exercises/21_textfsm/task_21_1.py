# -*- coding: utf-8 -*-
"""
Задание 21.1

Создать функцию parse_command_output. Параметры функции:
* template - имя файла, в котором находится шаблон TextFSM
  Например, templates/sh_ip_int_br.template
* command_output - вывод соответствующей команды show (строка)

Функция должна возвращать список:
* первый элемент - это список с названиями столбцов
* остальные элементы это списки, в котором находятся результаты обработки вывода

Проверить работу функции на выводе команды sh ip int br с оборудования
и шаблоне templates/sh_ip_int_br.template.

"""

# -*- coding: utf-8 -*-

import textfsm  # подключаем модуль textfsm


def parse_command_output(template, command_output):  # объявляем функцию parse_command_output
    with open(template) as tmpl:  # открываем файл
        parser = textfsm.TextFSM(tmpl)  # вызываем textfsm.TextFSM и сохраняем результат в parser
        header = parser.header  # сохраняем значение в header
        result = parser.ParseText(command_output)  # вызываем parser.ParseText и сохраняем результат в result
    return [header] + result  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("output/sh_ip_int_br.txt") as show:  # открываем файл
        output = show.read()  # вызываем show.read и сохраняем результат в output
    result = parse_command_output("templates/sh_ip_int_br.template", output)  # вызываем parse_command_output и сохраняем результат в result
    print(result)  # выводим результат
