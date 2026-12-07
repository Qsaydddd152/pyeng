# -*- coding: utf-8 -*-
"""
Задание 19.2

Создать функцию send_show_command_to_devices, которая отправляет одну и ту же
команду show на разные устройства в параллельных потоках, а затем записывает
вывод команд в файл. Вывод с устройств в файле может быть в любом порядке.

Параметры функции:
* devices - список словарей с параметрами подключения к устройствам
* command - команда
* filename - имя текстового файла, в который будут записаны выводы всех команд
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция ничего не возвращает.

Вывод команд должен быть записан в обычный текстовый файл в таком формате
(перед выводом команды надо написать имя хоста и саму команду):

R1#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.1   YES NVRAM  up                    up
Ethernet0/1                192.168.200.1   YES NVRAM  up                    up
R2#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.2   YES NVRAM  up                    up
Ethernet0/1                10.1.1.1        YES NVRAM  administratively down down
R3#sh ip int br
Interface                  IP-Address      OK? Method Status                Protocol
Ethernet0/0                192.168.100.3   YES NVRAM  up                    up
Ethernet0/1                unassigned      YES NVRAM  administratively down down

Для выполнения задания можно создавать любые дополнительные функции.

Проверить работу функции на устройствах из файла devices.yaml
"""

# -*- coding: utf-8 -*-

from itertools import repeat  # импортируем нужные имена из модуля itertools
from concurrent.futures import ThreadPoolExecutor  # импортируем нужные имена из модуля concurrent.futures

from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
import yaml  # подключаем модуль yaml


def send_show_command(device, command):  # объявляем функцию send_show_command
    with ConnectHandler(**device) as ssh:  # используем контекстный менеджер
        ssh.enable()  # вызываем ssh.enable
        result = ssh.send_command(command)  # вызываем ssh.send_command и сохраняем результат в result
        prompt = ssh.find_prompt()  # вызываем ssh.find_prompt и сохраняем результат в prompt
    return f"{prompt}{command}\n{result}\n"  # возвращаем результат


def send_show_command_to_devices(devices, command, filename, limit=3):  # объявляем функцию send_show_command_to_devices
    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        results = executor.map(send_show_command, devices, repeat(command))  # вызываем executor.map и сохраняем результат в results
        with open(filename, "w") as f:  # открываем файл
            for output in results:  # перебираем элементы
                f.write(output)  # вызываем f.write


if __name__ == "__main__":  # выполняем код только при запуске файла
    command = "sh ip int br"  # формируем строку и сохраняем в command
    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
    send_show_command_to_devices(devices, command, "result.txt")  # вызываем send_show_command_to_devices
