# -*- coding: utf-8 -*-
"""
Задание 19.3a

Создать функцию send_command_to_devices, которая отправляет список указанных
команд show на разные устройства в параллельных потоках, а затем записывает
вывод команд в файл. Вывод с устройств в файле может быть в любом порядке.

Параметры функции:
* devices - список словарей с параметрами подключения к устройствам
* commands_dict - словарь в котором указано на какое устройство отправлять
  какие команды. Пример словаря - commands
* filename - имя файла, в который будут записаны выводы всех команд
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция ничего не возвращает.

Вывод команд должен быть записан в файл в таком формате (перед выводом каждой
команды надо написать имя хоста и саму команду):

R2#sh arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  192.168.100.1          87   aabb.cc00.6500  ARPA   Ethernet0/0
Internet  192.168.100.2           -   aabb.cc00.6600  ARPA   Ethernet0/0
R1#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.1   YES NVRAM  up                    up
Ethernet0/1                192.168.200.1   YES NVRAM  up                    up
R1#sh arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.30.0.1               -   aabb.cc00.6530  ARPA   Ethernet0/3.300
Internet  10.100.0.1              -   aabb.cc00.6530  ARPA   Ethernet0/3.100
R3#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.3   YES NVRAM  up                    up
Ethernet0/1                unassigned      YES NVRAM  administratively down down
R3#sh ip route | ex -

Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 4 subnets, 2 masks
O        10.1.1.1/32 [110/11] via 192.168.100.1, 07:12:03, Ethernet0/0
O        10.30.0.0/24 [110/20] via 192.168.100.1, 07:12:03, Ethernet0/0


Для выполнения задания можно создавать любые дополнительные функции,
а также использовать функции созданные в предыдущих заданиях.

Проверить работу функции на устройствах из файла devices.yaml и словаре commands
"""

# -*- coding: utf-8 -*-

from itertools import repeat  # импортируем нужные имена из модуля itertools
from concurrent.futures import ThreadPoolExecutor, as_completed  # импортируем нужные имена из модуля concurrent.futures

from netmiko import ConnectHandler, NetMikoTimeoutException  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


commands = {  # создаем словарь commands
    "192.168.100.1": ["sh ip int br", "sh arp"],  # передаем очередной элемент
    "192.168.100.2": ["sh arp"],  # передаем очередной элемент
    "192.168.100.3": ["sh ip int br", "sh ip route | ex -"],  # передаем очередной элемент
}  # выполняем эту строку


def send_show_command(device, commands):  # объявляем функцию send_show_command
    output = ""  # формируем строку и сохраняем в output
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        for command in commands:  # перебираем элементы
            result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
            prompt = ssh.find_prompt()  # вызываем ssh.find_prompt и сохраняем результат в prompt
            output += f"{prompt}{command}\n{result}\n"  # добавляем значение к output
    return output  # возвращаем результат


def send_command_to_devices(devices, commands_dict, filename, limit=3):  # объявляем функцию send_command_to_devices
    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        futures = []  # создаем список futures
        for device in devices:  # перебираем элементы
            ip = device["host"]  # сохраняем значение в ip
            command = commands_dict[ip]  # сохраняем значение в command
            futures.append(executor.submit(send_show_command, device, command))  # добавляем элемент в список futures
        with open(filename, "w") as f:  # открываем файл
            for future in as_completed(futures):  # перебираем элементы
                f.write(future.result())  # вызываем f.write


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    send_command_to_devices(devices, commands, "result.txt")  # вызываем send_command_to_devices
