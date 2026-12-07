# -*- coding: utf-8 -*-
"""
Задание 19.4

Создать функцию send_commands_to_devices, которая отправляет команду show или config
на разные устройства в параллельных потоках, а затем записывает вывод команд в файл.

Параметры функции:
* devices - список словарей с параметрами подключения к устройствам
* filename - имя файла, в который будут записаны выводы всех команд
* show - команда show, которую нужно отправить (по умолчанию, значение None)
* config - команды конфигурационного режима, которые нужно отправить (по умолчанию None)
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция ничего не возвращает.

Аргументы show, config и limit должны передаваться только как ключевые. При передачи
этих аргументов как позиционных, должно генерироваться исключение TypeError.

In [4]: send_commands_to_devices(devices, 'result.txt', 'sh clock')
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-75adcfb4a005> in <module>
----> 1 send_commands_to_devices(devices, 'result.txt', 'sh clock')

TypeError: send_commands_to_devices() takes 2 positional argument but 3 were given


При вызове функции send_commands_to_devices, всегда должен передаваться
только один из аргументов show, config. Если передаются оба аргумента, должно
генерироваться исключение ValueError.


Вывод команд должен быть записан в файл в таком формате
(перед выводом команды надо написать имя хоста и саму команду):

R1#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.1   YES NVRAM  up                    up
Ethernet0/1                192.168.200.1   YES NVRAM  up                    up
R2#sh arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  192.168.100.1          76   aabb.cc00.6500  ARPA   Ethernet0/0
Internet  192.168.100.2           -   aabb.cc00.6600  ARPA   Ethernet0/0
Internet  192.168.100.3         173   aabb.cc00.6700  ARPA   Ethernet0/0
R3#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.3   YES NVRAM  up                    up
Ethernet0/1                unassigned      YES NVRAM  administratively down down

Пример вызова функции:
In [5]: send_commands_to_devices(devices, 'result.txt', show='sh clock')

In [6]: cat result.txt
R1#sh clock
*04:56:34.668 UTC Sat Mar 23 2019
R2#sh clock
*04:56:34.687 UTC Sat Mar 23 2019
R3#sh clock
*04:56:40.354 UTC Sat Mar 23 2019

In [11]: send_commands_to_devices(devices, 'result.txt', config='logging 10.5.5.5')

In [12]: cat result.txt
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R1(config)#logging 10.5.5.5
R1(config)#end
R1#
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R2(config)#logging 10.5.5.5
R2(config)#end
R2#
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R3(config)#logging 10.5.5.5
R3(config)#end
R3#

In [13]: commands = ['router ospf 55', 'network 0.0.0.0 255.255.255.255 area 0']

In [13]: send_commands_to_devices(devices, 'result.txt', config=commands)

In [14]: cat result.txt
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R1(config)#router ospf 55
R1(config-router)#network 0.0.0.0 255.255.255.255 area 0
R1(config-router)#end
R1#
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R2(config)#router ospf 55
R2(config-router)#network 0.0.0.0 255.255.255.255 area 0
R2(config-router)#end
R2#
config term
Enter configuration commands, one per line.  End with CNTL/Z.
R3(config)#router ospf 55
R3(config-router)#network 0.0.0.0 255.255.255.255 area 0
R3(config-router)#end
R3#


Для выполнения задания можно создавать любые дополнительные функции.
"""

# -*- coding: utf-8 -*-

from itertools import repeat  # импортируем нужные имена из модуля itertools
from concurrent.futures import ThreadPoolExecutor, as_completed  # импортируем нужные имена из модуля concurrent.futures

from netmiko import ConnectHandler, NetMikoTimeoutException  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


def send_show_command(device, command):  # объявляем функцию send_show_command
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
        prompt = ssh.find_prompt()  # вызываем ssh.find_prompt и сохраняем результат в prompt
    return f"{prompt}{command}\n{result}\n"  # возвращаем результат


def send_cfg_commands(device, commands):  # объявляем функцию send_cfg_commands
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_config_set(commands)  # вызываем ssh.send_config_set и сохраняем результат в result
    return f"{result}\n"  # возвращаем результат


def send_commands_to_devices(devices, filename, *, show=None, config=None, limit=3):  # объявляем функцию send_commands_to_devices
    if show and config:  # проверяем условие
        raise ValueError("Only one of the show/config arguments can be passed")  # выбрасываем исключение
    elif show is None and config is None:  # проверяем дополнительное условие
        raise ValueError("You need to pass one of the show/config arguments")  # выбрасываем исключение

    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        if show:  # проверяем условие
            futures = [executor.submit(send_show_command, device, show) for device in devices]  # создаем список futures
        elif config:  # проверяем дополнительное условие
            futures = [executor.submit(send_cfg_commands, device, config) for device in devices]  # создаем список futures

        with open(filename, "w") as f:  # открываем файл
            for future in futures:  # перебираем элементы
                f.write(future.result())  # вызываем f.write


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    send_commands_to_devices(devices, show=command, filename="result.txt")  # вызываем send_commands_to_devices
    send_commands_to_devices(devices, config="logging 10.5.5.5", filename="result.txt")  # вызываем send_commands_to_devices
