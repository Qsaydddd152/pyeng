# -*- coding: utf-8 -*-
"""
Задание 18.3

Создать функцию send_commands (для подключения по SSH используется netmiko).

Параметры функции:
* device - словарь с параметрами подключения к одному устройству
* show - одна команда show (строка)
* config - список с командами, которые надо выполнить в конфигурационном режиме

Аргументы show и config должны передаваться только как ключевые. При передачи
этих аргументов как позиционных, должно генерироваться исключение TypeError.

In [4]: send_commands(r1, 'sh clock')
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-75adcfb4a005> in <module>
----> 1 send_commands(r1, 'sh clock')

TypeError: send_commands() takes 1 positional argument but 2 were given


В зависимости от того, какой аргумент был передан, функция вызывает разные функции
внутри. При вызове функции send_commands, всегда должен передаваться
только один из аргументов show, config. Если передаются оба аргумента, должно
генерироваться исключение ValueError.

Далее комбинация из аргумента и соответствующей функции:
* show - функция send_show_command из задания 18.1
* config - функция send_config_commands из задания 18.2

Функция возвращает строку с результатами выполнения команд или команды.

Проверить работу функции:
* со списком команд commands
* командой command

Пример работы функции:

In [14]: send_commands(r1, show='sh clock')
Out[14]: '*17:06:12.278 UTC Wed Mar 13 2019'

In [15]: commands = ['username user5 password pass5', 'username user6 password pass6']

In [16]: send_commands(r1, config=commands)
Out[16]: 'config term\nEnter configuration commands, one per line.  End with CNTL/Z.\nR1(config)#username user5 password pass5\nR1(config)#username user6 password pass6\nR1(config)#end\nR1#'

"""

# -*- coding: utf-8 -*-

import yaml  # подключаем модуль yaml
from task_18_1 import send_show_command  # импортируем нужные имена из модуля task_18_1
from task_18_2 import send_config_commands  # импортируем нужные имена из модуля task_18_2


commands = ["logging 10.255.255.1", "logging buffered 20010", "no logging console"]  # создаем список commands
command = "sh ip int br"  # формируем строку и сохраняем в command


def send_commands(device, *, config=None, show=None):  # объявляем функцию send_commands
    if show and config:  # проверяем условие
        raise ValueError("Only one of the show/config arguments can be passed")  # выбрасываем исключение
    elif show:  # проверяем дополнительное условие
        return send_show_command(device, show)  # возвращаем результат
    elif config:  # проверяем дополнительное условие
        return send_config_commands(device, config)  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    commands = ["logging 10.255.255.1", "logging buffered 20010", "no logging console"]  # создаем список commands
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    r1 = devices[0]  # сохраняем значение в r1
    print(send_commands(r1, config=commands))  # выводим результат
    print(send_commands(r1, show=command))  # выводим результат
