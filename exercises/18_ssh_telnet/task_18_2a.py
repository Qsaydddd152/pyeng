# -*- coding: utf-8 -*-
"""
Задание 18.2a

Скопировать функцию send_config_commands из задания 18.2 и добавить параметр log,
который контролирует будет ли выводится на стандартный поток вывода информация о том
к какому устройству выполняется подключение.
По умолчанию, результат должен выводиться.

Пример работы функции:

In [13]: result = send_config_commands(r1, commands)
Подключаюсь к 192.168.100.1...

In [14]: result = send_config_commands(r1, commands, log=False)

In [15]:

Скрипт должен отправлять список команд commands на все устройства
из файла devices.yaml с помощью функции send_config_commands.
"""

# -*- coding: utf-8 -*-

from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


commands = ["logging 10.255.255.1", "logging buffered 20010", "no logging console"]  # создаем список commands


def send_config_commands(device, config_commands, log=True):  # объявляем функцию send_config_commands
    if log:  # проверяем условие
        print(f"Connecting to {device['host']}...")  # выводим результат
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_config_set(config_commands)  # вызываем ssh.send_config_set и сохраняем результат в result
    return result  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices

    for dev in devices:  # перебираем элементы
        print(send_config_commands(dev, commands))  # выводим результат
