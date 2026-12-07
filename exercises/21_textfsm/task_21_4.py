# -*- coding: utf-8 -*-
"""
Задание 21.4

Создать функцию send_and_parse_show_command.

Параметры функции:
* device_dict - словарь с параметрами подключения к одному устройству
* command - команда, которую надо выполнить
* templates_path - путь к каталогу с шаблонами TextFSM
* index - имя индекс файла, значение по умолчанию "index"

Функция должна подключаться к одному устройству, отправлять команду show
с помощью netmiko, а затем парсить вывод команды с помощью TextFSM.

Функция должна возвращать список словарей с результатами обработки
вывода команды (как в задании 21.1a):
* ключи - имена переменных в шаблоне TextFSM
* значения - части вывода, которые соответствуют переменным

Проверить работу функции на примере вывода команды sh ip int br
и устройствах из devices.yaml.
"""

# -*- coding: utf-8 -*-

import os  # подключаем модуль os
from pprint import pprint  # импортируем нужные имена из модуля pprint
from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


def send_and_parse_show_command(device_dict, command, templates_path):  # объявляем функцию send_and_parse_show_command
    if "NET_TEXTFSM" not in os.environ:  # проверяем условие
        os.environ["NET_TEXTFSM"] = templates_path  # выполняем эту строку
    with ConnectHandler(**device_dict) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        output = ssh.send_command(command, use_textfsm=True)  # вызываем ssh.send_command и сохраняем результат в output
    return output  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    full_pth = os.path.join(os.getcwd(), "templates")  # вызываем os.path.join и сохраняем результат в full_pth
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    for dev in devices:  # перебираем элементы
        result = send_and_parse_show_command(  # вызываем send_and_parse_show_command и сохраняем результат в result
            dev, "sh ip int br", templates_path=full_pth  # выполняем эту строку
        )  # выполняем эту строку
        pprint(result, width=120)  # вызываем pprint

# Second version without using use_textfsm in netmiko
from task_21_3 import parse_command_dynamic  # импортируем нужные имена из модуля task_21_3


def send_and_parse_show_command(device_dict, command, templates_path, index="index"):  # объявляем функцию send_and_parse_show_command
    attributes = {"Command": command, "Vendor": device_dict["device_type"]}  # создаем словарь attributes
    with ConnectHandler(**device_dict) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        output = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в output
        parsed_data = parse_command_dynamic(  # вызываем parse_command_dynamic и сохраняем результат в parsed_data
            output, attributes, templ_path=templates_path, index_file=index  # выполняем эту строку
        )  # выполняем эту строку
    return parsed_data  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    full_pth = os.path.join(os.getcwd(), "templates")  # вызываем os.path.join и сохраняем результат в full_pth
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    for dev in devices:  # перебираем элементы
        result = send_and_parse_show_command(  # вызываем send_and_parse_show_command и сохраняем результат в result
            dev, "sh ip int br", templates_path=full_pth  # выполняем эту строку
        )  # выполняем эту строку
        pprint(result, width=120)  # вызываем pprint
