# -*- coding: utf-8 -*-

"""
Задание 23.2

Скопировать класс CiscoTelnet из задания 22.2 и добавить классу поддержку
работы в менеджере контекста.
При выходе из блока менеджера контекста должно закрываться соединение.

Пример работы:

In [14]: r1_params = {
    ...:     'ip': '192.168.100.1',
    ...:     'username': 'cisco',
    ...:     'password': 'cisco',
    ...:     'secret': 'cisco'}

In [15]: from task_23_2 import CiscoTelnet

In [16]: with CiscoTelnet(**r1_params) as r1:
    ...:     print(r1.send_show_command('sh clock'))
    ...:
sh clock
*19:17:20.244 UTC Sat Apr 6 2019
R1#

In [17]: with CiscoTelnet(**r1_params) as r1:
    ...:     print(r1.send_show_command('sh clock'))
    ...:     raise ValueError('Возникла ошибка')
    ...:
sh clock
*19:17:38.828 UTC Sat Apr 6 2019
R1#
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-17-f3141be7c129> in <module>
      1 with CiscoTelnet(**r1_params) as r1:
      2     print(r1.send_show_command('sh clock'))
----> 3     raise ValueError('Возникла ошибка')
      4

ValueError: Возникла ошибка

Тест проверяет подключение с параметрами из файла devices.yaml. Там должны быть
указаны доступные устройства.
"""

# -*- coding: utf-8 -*-


import time  # подключаем модуль time
import telnetlib  # подключаем модуль telnetlib
import yaml  # подключаем модуль yaml


class CiscoTelnet:  # создаем класс CiscoTelnet
    def __init__(self, ip, username, password, secret):  # объявляем функцию __init__
        self.telnet = telnetlib.Telnet(ip)  # сохраняем значение в атрибут self.telnet
        self.telnet.read_until(b"Username:")  # вызываем self.telnet.read_until
        self._write_line(username)  # вызываем self._write_line
        self.telnet.read_until(b"Password:")  # вызываем self.telnet.read_until
        self._write_line(password)  # вызываем self._write_line
        self._write_line("enable")  # вызываем self._write_line
        self.telnet.read_until(b"Password:")  # вызываем self.telnet.read_until
        self._write_line(secret)  # вызываем self._write_line
        self._write_line("terminal length 0")  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        self.telnet.read_very_eager()  # вызываем self.telnet.read_very_eager

    def _write_line(self, line):  # объявляем функцию _write_line
        self.telnet.write(line.encode("ascii") + b"\n")  # вызываем self.telnet.write

    def send_show_command(self, command):  # объявляем функцию send_show_command
        self._write_line(command)  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        command_output = self.telnet.read_very_eager().decode("ascii")  # вызываем self.telnet.read_very_eager и сохраняем результат в command_output
        return command_output  # возвращаем результат

    def __enter__(self):  # объявляем функцию __enter__
        return self  # возвращаем результат

    def __exit__(self, exc_type, exc_val, exc_tb):  # объявляем функцию __exit__
        self.telnet.close()  # вызываем self.telnet.close


if __name__ == "__main__":  # выполняем код только при запуске файла
    r1_params = {  # создаем словарь r1_params
        "ip": "192.168.100.1",  # передаем очередной элемент
        "username": "cisco",  # передаем очередной элемент
        "password": "cisco",  # передаем очередной элемент
        "secret": "cisco",  # передаем очередной элемент
    }  # выполняем эту строку
    with CiscoTelnet(**r1_params) as r1:  # используем контекстный менеджер
        print(r1.send_show_command("sh clock"))  # выводим результат
