# -*- coding: utf-8 -*-
"""
Задание 18.1

Создать функцию send_show_command.

Функция подключается по SSH (с помощью netmiko) к ОДНОМУ устройству
и выполняет указанную команду.

Параметры функции:
* device - словарь с параметрами подключения к устройству
* command - команда, которую надо выполнить

Функция возвращает строку с выводом команды.

Скрипт должен отправлять команду command на все устройства из файла devices.yaml
с помощью функции send_show_command (эта часть кода написана).

"""

# -*- coding: utf-8 -*-

from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


def send_show_command(device, command):  # объявляем функцию send_show_command
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
    return result  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices

    for dev in devices:  # перебираем элементы
        print(send_show_command(dev, command))  # выводим результат
