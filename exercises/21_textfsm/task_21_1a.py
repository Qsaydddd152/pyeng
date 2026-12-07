# -*- coding: utf-8 -*-
"""
Задание 21.1a

Создать функцию parse_output_to_dict.

Параметры функции:
* template - имя файла, в котором находится шаблон TextFSM.
  Например, templates/sh_ip_int_br.template
* command_output - вывод соответствующей команды show (строка)

Функция должна возвращать список словарей:
* ключи - имена переменных в шаблоне TextFSM
* значения - части вывода, которые соответствуют переменным

Проверить работу функции на выводе команды output/sh_ip_int_br.txt
и шаблоне templates/sh_ip_int_br.template.
"""

# -*- coding: utf-8 -*-

from pprint import pprint  # импортируем нужные имена из модуля pprint
import textfsm  # подключаем модуль textfsm


def parse_output_to_dict(template, command_output):  # объявляем функцию parse_output_to_dict
    with open(template) as tmpl:  # открываем файл
        parser = textfsm.TextFSM(tmpl)  # вызываем textfsm.TextFSM и сохраняем результат в parser
        header = parser.header  # сохраняем значение в header
        result = parser.ParseText(command_output)  # вызываем parser.ParseText и сохраняем результат в result
    return [dict(zip(parser.header, line)) for line in result]  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("output/sh_ip_int_br.txt") as show:  # открываем файл
        output = show.read()  # вызываем show.read и сохраняем результат в output
    result = parse_output_to_dict("templates/sh_ip_int_br.template", output)  # вызываем parse_output_to_dict и сохраняем результат в result
    pprint(result, width=100)  # вызываем pprint


# ParseTextToDicts version
def parse_output_to_dict(template, command_output):  # объявляем функцию parse_output_to_dict
    with open(template) as template:  # открываем файл
        fsm = textfsm.TextFSM(template)  # вызываем textfsm.TextFSM и сохраняем результат в fsm
        result = fsm.ParseTextToDicts(command_output)  # вызываем fsm.ParseTextToDicts и сохраняем результат в result
    return result  # возвращаем результат
