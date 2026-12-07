# -*- coding: utf-8 -*-
"""
Задание 18.1a

Скопировать функцию send_show_command из задания 18.1 и переделать ее таким образом,
чтобы обрабатывалось исключение, которое генерируется при ошибке аутентификации
на устройстве.

При возникновении ошибки, на стандартный поток вывода должно выводиться
сообщение исключения.

Для проверки измените пароль на устройстве или в файле devices.yaml.
"""

# -*- coding: utf-8 -*-

import yaml  # подключаем модуль yaml
import sys  # подключаем модуль sys
from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
from paramiko.ssh_exception import AuthenticationException  # импортируем нужные имена из модуля paramiko.ssh_exception


def send_show_command(device, command):  # объявляем функцию send_show_command
    try:  # пробуем выполнить код
        with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
            ssh.enable()  # вызываем ssh.enable
            result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
            return result  # возвращаем результат
    except AuthenticationException as error:  # обрабатываем исключение
        print(error)  # выводим результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    for dev in devices:  # перебираем элементы
        result = send_show_command(dev, command)  # вызываем send_show_command и сохраняем результат в result
        print(result)  # выводим результат
