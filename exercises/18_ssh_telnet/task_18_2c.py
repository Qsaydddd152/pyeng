# -*- coding: utf-8 -*-
"""
Задание 18.2c

Скопировать функцию send_config_commands из задания 18.2b и переделать ее таким образом:

Если при выполнении команды возникла ошибка, спросить пользователя надо ли выполнять
остальные команды.

Варианты ответа [y]/n:
* y - выполнять остальные команды. Это значение по умолчанию,
  поэтому нажатие любой комбинации воспринимается как y
* n или no - не выполнять остальные команды

Функция send_config_commands по-прежнему должна возвращать кортеж из двух словарей:
* первый словарь с выводом команд, которые выполнились без ошибки
* второй словарь с выводом команд, которые выполнились с ошибками

Оба словаря в формате
* ключ - команда
* значение - вывод с выполнением команд

Проверить работу функции можно на одном устройстве.

Пример работы функции:

In [11]: result = send_config_commands(r1, commands)
Подключаюсь к 192.168.100.1...
Команда "logging 0255.255.1" выполнилась с ошибкой "Invalid input detected at '^' marker." на устройстве 192.168.100.1
Продолжать выполнять команды? [y]/n: y
Команда "logging" выполнилась с ошибкой "Incomplete command." на устройстве 192.168.100.1
Продолжать выполнять команды? [y]/n: n

In [12]: pprint(result)
({},
 {'logging': 'config term\n'
             'Enter configuration commands, one per line.  End with CNTL/Z.\n'
             'R1(config)#logging\n'
             '% Incomplete command.\n'
             '\n'
             'R1(config)#',
  'logging 0255.255.1': 'config term\n'
                        'Enter configuration commands, one per line.  End with '
                        'CNTL/Z.\n'
                        'R1(config)#logging 0255.255.1\n'
                        '                   ^\n'
                        "% Invalid input detected at '^' marker.\n"
                        '\n'
                        'R1(config)#'})

"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re
from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


commands_with_errors = ["logging 0255.255.1", "logging", "i"]  # создаем список commands_with_errors
correct_commands = ["logging buffered 20010", "ip http server"]  # создаем список correct_commands
commands = commands_with_errors + correct_commands  # сохраняем значение в commands


def send_config_commands(device, config_commands, log=True):  # объявляем функцию send_config_commands
    good_commands = {}  # создаем словарь good_commands
    bad_commands = {}  # создаем словарь bad_commands
    regex = "% (?P<errmsg>.+)"  # формируем строку и сохраняем в regex

    if log:  # проверяем условие
        print("Connecting to {}...".format(device["host"]))  # выводим результат
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        for command in config_commands:  # перебираем элементы
            result = ssh.send_config_set(command, exit_config_mode=False)  # вызываем ssh.send_config_set и сохраняем результат в result
            error_in_result = re.search(regex, result)  # вызываем re.search и сохраняем результат в error_in_result
            if error_in_result:  # проверяем условие
                message = (  # создаем кортеж message
                    'The "{}" command was executed with the error "{}" on the device {}'  # выполняем эту строку
                )  # выполняем эту строку
                print(  # выводим результат
                    message.format(command, error_in_result.group("errmsg"), ssh.host)  # вызываем message.format
                )  # выполняем эту строку
                bad_commands[command] = result  # сохраняем значение в bad_commands
                decision = input("Do you want to continue executing commands? [y]/n: ")  # запрашиваем данные у пользователя и сохраняем в decision
                if decision.lower() in ("n", "no"):  # проверяем условие
                    break  # прерываем цикл
            else:  # иначе выполняем эту ветку
                good_commands[command] = result  # сохраняем значение в good_commands
        ssh.exit_config_mode()  # вызываем ssh.exit_config_mode
    return good_commands, bad_commands  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices

    for dev in devices:  # перебираем элементы
        print(send_config_commands(dev, commands))  # выводим результат
