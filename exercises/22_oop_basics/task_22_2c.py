# -*- coding: utf-8 -*-

"""
Задание 22.2c

Скопировать класс CiscoTelnet из задания 22.2b и изменить метод send_config_commands
добавив проверку команд на ошибки.

У метода send_config_commands должен быть дополнительный параметр strict:
* strict=True значит, что при обнаружении ошибки, необходимо сгенерировать
  исключение ValueError (значение по умолчанию)
* strict=False значит, что при обнаружении ошибки, надо только вывести
  на стандартный поток вывода сообщене об ошибке

Метод дожен возвращать вывод аналогичный методу send_config_set
у netmiko (пример вывода ниже). Текст исключения и ошибки в примере ниже.

Пример создания экземпляра класса:
In [1]: from task_22_2c import CiscoTelnet

In [2]: r1_params = {
   ...:     'ip': '192.168.100.1',
   ...:     'username': 'cisco',
   ...:     'password': 'cisco',
   ...:     'secret': 'cisco'}

In [3]: r1 = CiscoTelnet(**r1_params)

In [4]: commands_with_errors = ['logging 0255.255.1', 'logging', 'a']
In [5]: correct_commands = ['logging buffered 20010', 'ip http server']
In [6]: commands = commands_with_errors+correct_commands

Использование метода send_config_commands:

In [7]: print(r1.send_config_commands(commands, strict=False))
При выполнении команды "logging 0255.255.1" на устройстве 192.168.100.1 возникла ошибка -> Invalid input detected at '^' marker.
При выполнении команды "logging" на устройстве 192.168.100.1 возникла ошибка -> Incomplete command.
При выполнении команды "a" на устройстве 192.168.100.1 возникла ошибка -> Ambiguous command:  "a"
conf t
Enter configuration commands, one per line.  End with CNTL/Z.
R1(config)#logging 0255.255.1
                   ^
% Invalid input detected at '^' marker.

R1(config)#logging
% Incomplete command.

R1(config)#a
% Ambiguous command:  "a"
R1(config)#logging buffered 20010
R1(config)#ip http server
R1(config)#end
R1#

In [8]: print(r1.send_config_commands(commands, strict=True))
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-8-0abc1ed8602e> in <module>
----> 1 print(r1.send_config_commands(commands, strict=True))

...

ValueError: При выполнении команды "logging 0255.255.1" на устройстве 192.168.100.1 возникла ошибка -> Invalid input detected at '^' marker.

"""

# -*- coding: utf-8 -*-


import time  # подключаем модуль time
import telnetlib  # подключаем модуль telnetlib
import yaml  # подключаем модуль yaml
from textfsm import clitable  # импортируем нужные имена из модуля textfsm
import re  # подключаем модуль re


class CiscoTelnet:  # создаем класс CiscoTelnet
    def __init__(self, ip, username, password, secret):  # объявляем функцию __init__
        self.ip = ip  # сохраняем значение в атрибут self.ip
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

    def _error_in_command(self, command, result, strict):  # объявляем функцию _error_in_command
        regex = "% (?P<err>.+)"  # формируем строку и сохраняем в regex
        template = (  # создаем кортеж template
            'When executing the command "{cmd}" on device {device}, '  # выполняем эту строку
            "an error occurred -> {error}"  # выполняем эту строку
        )  # выполняем эту строку
        error_in_cmd = re.search(regex, result)  # вызываем re.search и сохраняем результат в error_in_cmd
        if error_in_cmd:  # проверяем условие
            message = template.format(  # вызываем template.format и сохраняем результат в message
                cmd=command, device=self.ip, error=error_in_cmd.group("err")  # сохраняем значение в cmd
            )  # выполняем эту строку
            if strict:  # проверяем условие
                raise ValueError(message)  # выбрасываем исключение
            else:  # иначе выполняем эту ветку
                print(message)  # выводим результат

    def send_config_commands(self, commands, strict=True):  # объявляем функцию send_config_commands
        output = ""  # формируем строку и сохраняем в output
        if isinstance(commands, str):  # проверяем условие
            commands = [commands]  # создаем список commands
        self._write_line("conf t")  # вызываем self._write_line
        for command in commands:  # перебираем элементы
            self._write_line(command)  # вызываем self._write_line
            time.sleep(1)  # вызываем time.sleep
            result = self.telnet.read_very_eager().decode("ascii")  # вызываем self.telnet.read_very_eager и сохраняем результат в result
            output += result  # добавляем значение к output
            self._error_in_command(command, result, strict=strict)  # вызываем self._error_in_command
        self._write_line("end")  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        output += self.telnet.read_very_eager().decode("ascii")  # добавляем значение к output
        return output  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    r1_params = {  # создаем словарь r1_params
        "ip": "192.168.100.1",  # передаем очередной элемент
        "username": "cisco",  # передаем очередной элемент
        "password": "cisco",  # передаем очередной элемент
        "secret": "cisco",  # передаем очередной элемент
    }  # выполняем эту строку
    r1 = CiscoTelnet(**r1_params)  # вызываем CiscoTelnet и сохраняем результат в r1
    print(r1.send_config_commands(commands, strict=False))  # выводим результат
