# -*- coding: utf-8 -*-

"""
Задание 24.2c

Скопировать класс MyNetmiko из задания 24.2b.
Проверить, что метод send_command кроме команду, принимает еще и дополнительные
аргументы, например, strip_command.

Если возникает ошибка, переделать метод таким образом, чтобы он принимал
любые аргументы, которые поддерживает netmiko.


In [2]: from task_24_2c import MyNetmiko

In [3]: r1 = MyNetmiko(**device_params)

In [4]: r1.send_command('sh ip int br', strip_command=False)
Out[4]: 'sh ip int br\nInterface                  IP-Address      OK? Method Status                Protocol\nEthernet0/0                192.168.100.1   YES NVRAM  up                    up      \nEthernet0/1                192.168.200.1   YES NVRAM  up                    up      \nEthernet0/2                190.16.200.1    YES NVRAM  up                    up      \nEthernet0/3                192.168.230.1   YES NVRAM  up                    up      \nEthernet0/3.100            10.100.0.1      YES NVRAM  up                    up      \nEthernet0/3.200            10.200.0.1      YES NVRAM  up                    up      \nEthernet0/3.300            10.30.0.1       YES NVRAM  up                    up      '

In [5]: r1.send_command('sh ip int br', strip_command=True)
Out[5]: 'Interface                  IP-Address      OK? Method Status                Protocol\nEthernet0/0                192.168.100.1   YES NVRAM  up                    up      \nEthernet0/1                192.168.200.1   YES NVRAM  up                    up      \nEthernet0/2                190.16.200.1    YES NVRAM  up                    up      \nEthernet0/3                192.168.230.1   YES NVRAM  up                    up      \nEthernet0/3.100            10.100.0.1      YES NVRAM  up                    up      \nEthernet0/3.200            10.200.0.1      YES NVRAM  up                    up      \nEthernet0/3.300            10.30.0.1       YES NVRAM  up                    up      '

"""

# -*- coding: utf-8 -*-


from netmiko.cisco.cisco_ios import CiscoIosSSH  # импортируем нужные имена из модуля netmiko.cisco.cisco_ios
import re  # подключаем модуль re
from task_24_2a import ErrorInCommand  # импортируем нужные имена из модуля task_24_2a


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

    def send_config_set(self, commands):  # объявляем функцию send_config_set
        if isinstance(commands, str):  # проверяем условие
            commands = [commands]  # создаем список commands
        commands_output = ""  # формируем строку и сохраняем в commands_output
        commands_output += self.config_mode()  # добавляем значение к commands_output
        for command in commands:  # перебираем элементы
            result = super().send_config_set(command, exit_config_mode=False)  # вызываем super и сохраняем результат в result
            commands_output += result  # добавляем значение к commands_output
            self._check_error_in_command(command, result)  # вызываем self._check_error_in_command
        commands_output += self.exit_config_mode()  # добавляем значение к commands_output
        return commands_output  # возвращаем результат
