# -*- coding: utf-8 -*-
"""
Задание 19.3

Создать функцию send_command_to_devices, которая отправляет разные
команды show на разные устройства в параллельных потоках, а затем записывает
вывод команд в файл. Вывод с устройств в файле может быть в любом порядке.

Параметры функции:
* devices - список словарей с параметрами подключения к устройствам
* commands_dict - словарь в котором указано на какое устройство отправлять
  какую команду. Пример словаря - commands
* filename - имя файла, в который будут записаны выводы всех команд
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция ничего не возвращает.

Вывод команд должен быть записан в файл в таком формате (перед выводом
команды надо написать имя хоста и саму команду):

R1#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.1   YES NVRAM  up                    up
Ethernet0/1                192.168.200.1   YES NVRAM  up                    up
R2#sh int desc
Interface                      Status         Protocol Description
Et0/0                          up             up
Et0/1                          up             up
Et0/2                          admin down     down
Et0/3                          admin down     down
Lo9                            up             up
Lo19                           up             up
R3#sh run | s ^router ospf
router ospf 1
 network 0.0.0.0 255.255.255.255 area 0


Для выполнения задания можно создавать любые дополнительные функции.

Проверить работу функции на устройствах из файла devices.yaml и словаре commands
"""

# -*- coding: utf-8 -*-

from itertools import repeat  # импортируем нужные имена из модуля itertools
from concurrent.futures import ThreadPoolExecutor, as_completed  # импортируем нужные имена из модуля concurrent.futures

from netmiko import ConnectHandler, NetMikoTimeoutException  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


commands = {  # создаем словарь commands
    "192.168.100.1": "sh ip int br",  # передаем очередной элемент
    "192.168.100.2": "sh arp",  # передаем очередной элемент
    "192.168.100.3": "sh ip int br",  # передаем очередной элемент
}  # выполняем эту строку


def send_show_command(device, command):  # объявляем функцию send_show_command
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
        prompt = ssh.find_prompt()  # вызываем ssh.find_prompt и сохраняем результат в prompt
    return f"{prompt}{command}\n{result}\n"  # возвращаем результат


def send_command_to_devices(devices, commands_dict, filename, limit=3):  # объявляем функцию send_command_to_devices
    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        futures = [  # создаем список futures
            executor.submit(send_show_command, device, commands_dict[device["host"]])  # вызываем executor.submit
            for device in devices  # перебираем элементы
        ]  # выполняем эту строку
        with open(filename, "w") as f:  # открываем файл
            for future in as_completed(futures):  # перебираем элементы
                f.write(future.result())  # вызываем f.write


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    send_command_to_devices(devices, commands, "result.txt")  # вызываем send_command_to_devices
