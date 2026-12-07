# -*- coding: utf-8 -*-

"""
Задание 24.2d

Скопировать класс MyNetmiko из задания 24.2c или задания 24.2b.

Добавить параметр ignore_errors в метод send_config_set.
Если передано истинное значение, не надо выполнять проверку на ошибки и метод должен
работать точно так же как метод send_config_set в netmiko.
Если значение ложное, ошибки должны проверяться.

По умолчанию ошибки должны игнорироваться.


In [2]: from task_24_2d import MyNetmiko

In [3]: r1 = MyNetmiko(**device_params)

In [6]: r1.send_config_set('lo')
Out[6]: 'config term\nEnter configuration commands, one per line.  End with CNTL/Z.\nR1(config)#lo\n% Incomplete command.\n\nR1(config)#end\nR1#'

In [7]: r1.send_config_set('lo', ignore_errors=True)
Out[7]: 'config term\nEnter configuration commands, one per line.  End with CNTL/Z.\nR1(config)#lo\n% Incomplete command.\n\nR1(config)#end\nR1#'

In [8]: r1.send_config_set('lo', ignore_errors=False)
---------------------------------------------------------------------------
ErrorInCommand                            Traceback (most recent call last)
<ipython-input-8-704f2e8d1886> in <module>()
----> 1 r1.send_config_set('lo', ignore_errors=False)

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
        regex = "^.+\n(.*\n)*% (?P<err>.+)"  # формируем строку и сохраняем в regex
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

    def send_config_set(self, commands, ignore_errors=True, *args, **kwargs):  # объявляем функцию send_config_set
        if ignore_errors:  # проверяем условие
            output = super().send_config_set(commands, *args, **kwargs)  # вызываем super и сохраняем результат в output
            return output  # возвращаем результат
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
