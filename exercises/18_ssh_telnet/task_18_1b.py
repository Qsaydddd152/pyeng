# -*- coding: utf-8 -*-
"""
Задание 18.1b

Скопировать функцию send_show_command из задания 18.1a и переделать ее таким образом,
чтобы обрабатывалось не только исключение, которое генерируется при ошибке
аутентификации на устройстве, но и исключение, которое генерируется, когда IP-адрес
устройства недоступен.

При возникновении ошибки, на стандартный поток вывода должно выводиться
сообщение исключения.

Для проверки измените IP-адрес на устройстве или в файле devices.yaml.
"""

# -*- coding: utf-8 -*-

import yaml  # подключаем модуль yaml
import sys  # подключаем модуль sys
from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
from netmiko.exceptions import SSHException  # импортируем нужные имена из модуля netmiko.exceptions


def send_show_command(device, command):  # объявляем функцию send_show_command
    try:  # пробуем выполнить код
        with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
            ssh.enable()  # вызываем ssh.enable
            result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
            return result  # возвращаем результат
    except SSHException as error:  # обрабатываем исключение
        print(error)  # выводим результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    r1 = devices[0]  # сохраняем значение в r1
    result = send_show_command(r1, command)  # вызываем send_show_command и сохраняем результат в result
    print(result)  # выводим результат
