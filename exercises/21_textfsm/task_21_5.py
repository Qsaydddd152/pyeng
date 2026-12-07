# -*- coding: utf-8 -*-
"""
Задание 21.5

Создать функцию send_and_parse_command_parallel.

Функция send_and_parse_command_parallel должна запускать в
параллельных потоках функцию send_and_parse_show_command из задания 21.4.

Параметры функции send_and_parse_command_parallel:
* devices - список словарей с параметрами подключения к устройствам
* command - команда
* templates_path - путь к каталогу с шаблонами TextFSM
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция должна возвращать словарь:
* ключи - IP-адрес устройства с которого получен вывод
* значения - список словарей (вывод который возвращает функция send_and_parse_show_command)

Пример словаря:
{'192.168.100.1': [{'address': '192.168.100.1',
                    'intf': 'Ethernet0/0',
                    'protocol': 'up',
                    'status': 'up'},
                   {'address': '192.168.200.1',
                    'intf': 'Ethernet0/1',
                    'protocol': 'up',
                    'status': 'up'}],
 '192.168.100.2': [{'address': '192.168.100.2',
                    'intf': 'Ethernet0/0',
                    'protocol': 'up',
                    'status': 'up'},
                   {'address': '10.100.23.2',
                    'intf': 'Ethernet0/1',
                    'protocol': 'up',
                    'status': 'up'}]}

Проверить работу функции на примере вывода команды sh ip int br
и устройствах из devices.yaml.
"""

# -*- coding: utf-8 -*-

from task_21_4 import send_and_parse_show_command  # импортируем нужные имена из модуля task_21_4
from concurrent.futures import ThreadPoolExecutor, as_completed  # импортируем нужные имена из модуля concurrent.futures
from pprint import pprint  # импортируем нужные имена из модуля pprint
import os  # подключаем модуль os
import yaml  # подключаем модуль yaml


def send_and_parse_command_parallel(devices, command, templates_path, limit=3):  # объявляем функцию send_and_parse_command_parallel
    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        result_all = [  # создаем список result_all
            executor.submit(  # вызываем executor.submit
                send_and_parse_show_command, device, command, templates_path  # выполняем эту строку
            )  # выполняем эту строку
            for device in devices  # перебираем элементы
        ]  # выполняем эту строку
        output = {device["host"]: f.result() for device, f in zip(devices, result_all)}  # создаем словарь output
    return output  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    command = "sh ip int br"  # формируем строку и сохраняем в command
    path_dir = f"{os.getcwd()}/templates"  # формируем строку и сохраняем в path_dir
    pprint(send_and_parse_command_parallel(devices, command, path_dir))  # вызываем pprint
