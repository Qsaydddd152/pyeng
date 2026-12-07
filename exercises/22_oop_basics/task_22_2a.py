# -*- coding: utf-8 -*-

"""
Задание 22.2a

Скопировать класс CiscoTelnet из задания 22.2 и изменить
метод send_show_command добавив три параметра:

* parse - контролирует то, будет возвращаться обычный вывод команды или список словарей,
  полученный после обработки с помощью TextFSM.
  При parse=True должен возвращаться список словарей, а parse=False обычный вывод.
  Значение по умолчанию - True.
* templates - путь к каталогу с шаблонами. Значение по умолчанию - "templates"
* index - имя файла, где хранится соответствие между командами и шаблонами.
  Значение по умолчанию - "index"


Пример создания экземпляра класса:

In [1]: r1_params = {
   ...:     'ip': '192.168.100.1',
   ...:     'username': 'cisco',
   ...:     'password': 'cisco',
   ...:     'secret': 'cisco'}

In [2]: from task_22_2a import CiscoTelnet

In [3]: r1 = CiscoTelnet(**r1_params)

Использование метода send_show_command:
In [4]: r1.send_show_command("sh ip int br", parse=True)
Out[4]:
[{'intf': 'Ethernet0/0',
  'address': '192.168.100.1',
  'status': 'up',
  'protocol': 'up'},
 {'intf': 'Ethernet0/1',
  'address': '192.168.200.1',
  'status': 'up',
  'protocol': 'up'},
 {'intf': 'Ethernet0/2',
  'address': '192.168.130.1',
  'status': 'up',
  'protocol': 'up'}]

In [5]: r1.send_show_command("sh ip int br", parse=False)
Out[5]: 'sh ip int br\r\nInterface                  IP-Address      OK? Method Status
Protocol\r\nEthernet0/0                192.168.100.1   YES NVRAM  up
up      \r\nEthernet0/1                192.168.200.1   YES NVRAM  up...'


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

    def send_show_command(self, command, parse=True, templates="templates", index="index"):  # объявляем функцию send_show_command
        self._write_line(command)  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        command_output = self.telnet.read_very_eager().decode("ascii")  # вызываем self.telnet.read_very_eager и сохраняем результат в command_output
        if not parse:  # проверяем условие
            return command_output  # возвращаем результат
        attributes = {"Command": command, "Vendor": "cisco_ios"}  # создаем словарь attributes
        cli = clitable.CliTable("index", templates)  # вызываем clitable.CliTable и сохраняем результат в cli
        cli.ParseCmd(command_output, attributes)  # вызываем cli.ParseCmd
        return [dict(zip(cli.header, row)) for row in cli]  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    r1_params = {  # создаем словарь r1_params
        "ip": "192.168.100.1",  # передаем очередной элемент
        "username": "cisco",  # передаем очередной элемент
        "password": "cisco",  # передаем очередной элемент
        "secret": "cisco",  # передаем очередной элемент
    }  # выполняем эту строку
    r1 = CiscoTelnet(**r1_params)  # вызываем CiscoTelnet и сохраняем результат в r1
    print(r1.send_show_command("sh ip int br"))  # выводим результат
    print(r1.send_show_command("sh ip int br", parse=False))  # выводим результат
