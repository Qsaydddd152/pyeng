# -*- coding: utf-8 -*-

"""
Задание 24.2b

Скопировать класс MyNetmiko из задания 24.2a.

Дополнить функционал метода send_config_set netmiko и добавить в него проверку
на ошибки с помощью метода _check_error_in_command.

Метод send_config_set должен отправлять команды по одной и проверять каждую на ошибки.
Если при выполнении команд не обнаружены ошибки, метод send_config_set возвращает
вывод команд.

In [2]: from task_24_2b import MyNetmiko

In [3]: r1 = MyNetmiko(**device_params)

In [4]: r1.send_config_set('lo')
---------------------------------------------------------------------------
ErrorInCommand                            Traceback (most recent call last)
<ipython-input-2-8e491f78b235> in <module>()
----> 1 r1.send_config_set('lo')

...
ErrorInCommand: При выполнении команды "lo" на устройстве 192.168.100.1 возникла ошибка "Incomplete command."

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

    def send_command(self, command):  # объявляем функцию send_command
        command_output = super().send_command(command)  # вызываем super и сохраняем результат в command_output
        self._check_error_in_command(command, command_output)  # вызываем self._check_error_in_command
        return command_output  # возвращаем результат

    def send_config_set(self, commands):  # объявляем функцию send_config_set
        if isinstance(commands, str):  # проверяем условие
            commands = [commands]  # создаем список commands
        commands_output = ""  # формируем строку и сохраняем в commands_output
        self.config_mode()  # вызываем self.config_mode
        for command in commands:  # перебираем элементы
            result = super().send_config_set(command, exit_config_mode=False)  # вызываем super и сохраняем результат в result
            commands_output += result  # добавляем значение к commands_output
            self._check_error_in_command(command, result)  # вызываем self._check_error_in_command
        self.exit_config_mode()  # вызываем self.exit_config_mode
        return commands_output  # возвращаем результат
