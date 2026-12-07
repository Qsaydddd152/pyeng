# -*- coding: utf-8 -*-

"""
Задание 22.2b

Скопировать класс CiscoTelnet из задания 22.2a и добавить метод send_config_commands.


Метод send_config_commands должен уметь отправлять одну команду конфигурационного
режима и список команд.
Метод должен возвращать вывод аналогичный методу send_config_set у netmiko
(пример вывода ниже).

Пример создания экземпляра класса:
In [1]: from task_22_2b import CiscoTelnet

In [2]: r1_params = {
   ...:     'ip': '192.168.100.1',
   ...:     'username': 'cisco',
   ...:     'password': 'cisco',
   ...:     'secret': 'cisco'}

In [3]: r1 = CiscoTelnet(**r1_params)

Использование метода send_config_commands:

In [5]: r1.send_config_commands('logging 10.1.1.1')
Out[5]: 'conf t\r\nEnter configuration commands, one per line.  End with CNTL/Z.\r\nR1(config)#logging 10.1.1.1\r\nR1(config)#end\r\nR1#'

In [6]: r1.send_config_commands(['interface loop55', 'ip address 5.5.5.5 255.255.255.255'])
Out[6]: 'conf t\r\nEnter configuration commands, one per line.  End with CNTL/Z.\r\nR1(config)#interface loop55\r\nR1(config-if)#ip address 5.5.5.5 255.255.255.255\r\nR1(config-if)#end\r\nR1#'

"""

# -*- coding: utf-8 -*-


import time  # подключаем модуль time
import telnetlib  # подключаем модуль telnetlib
import yaml  # подключаем модуль yaml
from textfsm import clitable  # импортируем нужные имена из модуля textfsm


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

    def send_show_command(self, command, parse=True, templates="templates"):  # объявляем функцию send_show_command
        self._write_line(command)  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        command_output = self.telnet.read_very_eager().decode("ascii")  # вызываем self.telnet.read_very_eager и сохраняем результат в command_output
        if not parse:  # проверяем условие
            return command_output  # возвращаем результат
        attributes = {"Command": command, "Vendor": "cisco_ios"}  # создаем словарь attributes
        cli = clitable.CliTable("index", templates)  # вызываем clitable.CliTable и сохраняем результат в cli
        cli.ParseCmd(command_output, attributes)  # вызываем cli.ParseCmd
        return [dict(zip(cli.header, row)) for row in cli]  # возвращаем результат

    def send_config_commands(self, commands):  # объявляем функцию send_config_commands
        if isinstance(commands, str):  # проверяем условие
            commands = [commands]  # создаем список commands
        commands = ["conf t", *commands, "end"]  # создаем список commands
        output = ""  # формируем строку и сохраняем в output
        for command in commands:  # перебираем элементы
            self._write_line(command)  # вызываем self._write_line
            output += self.telnet.read_until(b"#").decode("ascii")  # добавляем значение к output
        return output  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    r1_params = {  # создаем словарь r1_params
        "ip": "192.168.100.1",  # передаем очередной элемент
        "username": "cisco",  # передаем очередной элемент
        "password": "cisco",  # передаем очередной элемент
        "secret": "cisco",  # передаем очередной элемент
    }  # выполняем эту строку
    r1 = CiscoTelnet(**r1_params)  # вызываем CiscoTelnet и сохраняем результат в r1
    print(r1.send_config_commands("logging 10.1.1.1"))  # выводим результат
    print(  # выводим результат
        r1.send_config_commands(  # вызываем r1.send_config_commands
            ["interface loop55", "ip address 5.5.5.5 255.255.255.255"]  # выполняем эту строку
        )  # выполняем эту строку
    )  # выполняем эту строку
