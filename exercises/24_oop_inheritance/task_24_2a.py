# -*- coding: utf-8 -*-

"""
Задание 24.2a

Скопировать и дополнить класс MyNetmiko из задания 24.2.

Добавить метод _check_error_in_command, который выполняет проверку на такие ошибки:
 * Invalid input detected, Incomplete command, Ambiguous command

Метод ожидает как аргумент команду и вывод команды.
Если в выводе не обнаружена ошибка, метод ничего не возвращает.
Если в выводе найдена ошибка, метод должен генерировать исключение ErrorInCommand
с сообщением о том какая ошибка была обнаружена, на каком устройстве и в какой команде.

Исключение ErrorInCommand создано в файле задания.

Переписать метод send_command netmiko, добавив в него проверку на ошибки.

In [2]: from task_24_2a import MyNetmiko

In [3]: r1 = MyNetmiko(**device_params)

In [4]: r1.send_command('sh ip int br')
Out[4]: 'Interface                  IP-Address      OK? Method Status                Protocol\nEthernet0/0                192.168.100.1   YES NVRAM  up                    up      \nEthernet0/1                192.168.200.1   YES NVRAM  up                    up      \nEthernet0/2                190.16.200.1    YES NVRAM  up                    up      \nEthernet0/3                192.168.230.1   YES NVRAM  up                    up      \nEthernet0/3.100            10.100.0.1      YES NVRAM  up                    up      \nEthernet0/3.200            10.200.0.1      YES NVRAM  up                    up      \nEthernet0/3.300            10.30.0.1       YES NVRAM  up                    up      '

In [5]: r1.send_command('sh ip br')
---------------------------------------------------------------------------
ErrorInCommand                            Traceback (most recent call last)
<ipython-input-2-1c60b31812fd> in <module>()
----> 1 r1.send_command('sh ip br')
...
ErrorInCommand: При выполнении команды "sh ip br" на устройстве 192.168.100.1 возникла ошибка "Invalid input detected at '^' marker."

"""

# -*- coding: utf-8 -*-


from netmiko.cisco.cisco_ios import CiscoIosSSH  # импортируем нужные имена из модуля netmiko.cisco.cisco_ios
import re  # подключаем модуль re


class ErrorInCommand(Exception):  # создаем класс ErrorInCommand
    """
    An exception is raised if an error occurs while executing
    a command on the device.
    """


class MyNetmiko(CiscoIosSSH):  # создаем класс MyNetmiko
    def __init__(self, **device_params):  # объявляем функцию __init__
        super().__init__(**device_params)  # вызываем super
        self.enable()  # вызываем self.enable

    def _check_error_in_command(self, command, result):  # объявляем функцию _check_error_in_command
        regex = "% (?P<err>.+)"  # формируем строку и сохраняем в regex
        message = 'The "{cmd}" command was executed with the error "{error}" on the device {device}'  # формируем строку и сохраняем в message
        error_in_cmd = re.search(regex, result)  # вызываем re.search и сохраняем результат в error_in_cmd
        if error_in_cmd:  # проверяем условие
            raise ErrorInCommand(  # выбрасываем исключение
                message.format(  # вызываем message.format
                    cmd=command, device=self.host, error=error_in_cmd.group("err")  # сохраняем значение в cmd
                )  # выполняем эту строку
            )  # выполняем эту строку

    def send_command(self, command, *args, **kwargs):  # объявляем функцию send_command
        command_output = super().send_command(command, *args, **kwargs)  # вызываем super и сохраняем результат в command_output
        self._check_error_in_command(command, command_output)  # вызываем self._check_error_in_command
        return command_output  # возвращаем результат
