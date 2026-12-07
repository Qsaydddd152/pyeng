# -*- coding: utf-8 -*-
"""
Задание 20.5a

Создать функцию configure_vpn, которая использует
шаблоны из задания 20.5 для настройки VPN на маршрутизаторах
на основе данных в словаре data.

Параметры функции:
* src_device_params - словарь с параметрами подключения к устройству 1
* dst_device_params - словарь с параметрами подключения к устройству 2
* src_template - имя файла с шаблоном, который создает конфигурацию для строны 1
* dst_template - имя файла с шаблоном, который создает конфигурацию для строны 2
* vpn_data_dict - словарь со значениями, которые надо подставить в шаблоны

Функция должна настроить VPN на основе шаблонов
и данных на каждом устройстве с помощью netmiko.
Функция возвращает кортеж с выводом команд с двух
маршрутизаторов (вывод, которые возвращает метод netmiko send_config_set).
Первый элемент кортежа - вывод с первого устройства (строка),
второй элемент кортежа - вывод со второго устройства.

При этом, в словаре data не указан номер интерфейса Tunnel,
который надо использовать.
Номер надо определить самостоятельно на основе информации с оборудования.
Если на маршрутизаторе нет интерфейсов Tunnel,
взять номер 0, если есть взять ближайший свободный номер,
но одинаковый для двух маршрутизаторов.

Например, если на маршрутизаторе src такие интерфейсы: Tunnel1, Tunnel4.
А на маршрутизаторе dest такие: Tunnel2, Tunnel3, Tunnel8.
Первый свободный номер одинаковый для двух маршрутизаторов будет 5.
И надо будет настроить интерфейс Tunnel 5.

Для этого задания тест проверяет работу функции на первых двух устройствах
из файла devices.yaml. И проверяет, что в выводе есть команды настройки
интерфейсов, но при этом не проверяет настроенные номера тунелей и другие команды.
Они должны быть, но тест упрощен, чтобы было больше свободы выполнения.
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re

import yaml  # подключаем модуль yaml
from netmiko import ConnectHandler  # импортируем нужные имена из модуля netmiko
from task_20_5 import create_vpn_config  # импортируем нужные имена из модуля task_20_5


def get_free_tunnel_number(src, dst):  # объявляем функцию get_free_tunnel_number
    nums = [int(num) for num in re.findall(r"Tunnel(\d+)", src + dst)]  # создаем список nums
    if not nums:  # проверяем условие
        return 0  # возвращаем результат
    diff = set(range(min(nums), max(nums) + 1)) - set(nums)  # вызываем set и сохраняем результат в diff
    if diff:  # проверяем условие
        return min(diff)  # возвращаем результат
    else:  # иначе выполняем эту ветку
        return max(nums) + 1  # возвращаем результат


def configure_vpn(  # объявляем функцию configure_vpn
    src_device_params, dst_device_params, src_template, dst_template, vpn_data_dict  # выполняем эту строку
):  # выполняем эту строку
    with ConnectHandler(**src_device_params) as src, ConnectHandler(  # используем контекстный менеджер
        **dst_device_params  # выполняем эту строку
    ) as dst:  # выполняем эту строку
        src.enable()  # вызываем src.enable
        dst.enable()  # вызываем dst.enable
        tunnels_src = src.send_command("sh run | include ^interface Tunnel")  # вызываем src.send_command и сохраняем результат в tunnels_src
        tunnels_dst = dst.send_command("sh run | include ^interface Tunnel")  # вызываем dst.send_command и сохраняем результат в tunnels_dst
        tun_num = get_free_tunnel_number(tunnels_src, tunnels_dst)  # вызываем get_free_tunnel_number и сохраняем результат в tun_num
        vpn_data_dict["tun_num"] = tun_num  # сохраняем значение в vpn_data_dict
        vpn1, vpn2 = create_vpn_config(src_template, dst_template, vpn_data_dict)  # выполняем эту строку
        output1 = src.send_config_set(vpn1.split("\n"))  # вызываем src.send_config_set и сохраняем результат в output1
        output2 = dst.send_config_set(vpn2.split("\n"))  # вызываем dst.send_config_set и сохраняем результат в output2
    return output1, output2  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    template1 = "templates/gre_ipsec_vpn_1.txt"  # формируем строку и сохраняем в template1
    template2 = "templates/gre_ipsec_vpn_2.txt"  # формируем строку и сохраняем в template2

    data = {  # создаем словарь data
        "tun_num": None,  # передаем очередной элемент
        "wan_ip_1": "192.168.100.1",  # передаем очередной элемент
        "wan_ip_2": "192.168.100.2",  # передаем очередной элемент
        "tun_ip_1": "10.0.1.1 255.255.255.252",  # передаем очередной элемент
        "tun_ip_2": "10.0.1.2 255.255.255.252",  # передаем очередной элемент
    }  # выполняем эту строку

    with open("devices.yaml") as f:  # открываем файл
        devices = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в devices
        r1, r2 = devices[:2]  # выполняем эту строку
    configure_vpn(r1, r2, template1, template2, data)  # вызываем configure_vpn
