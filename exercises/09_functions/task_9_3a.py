# -*- coding: utf-8 -*-
"""
Задание 9.3a

Сделать копию функции get_int_vlan_map из задания 9.3.

Дополнить функцию: добавить поддержку конфигурации, когда настройка access-порта
выглядит так:
    interface FastEthernet0/20
        switchport mode access
        duplex auto

То есть, порт находится в VLAN 1

В таком случае, в словарь портов должна добавляться информация, что порт в VLAN 1
Пример словаря:
    {'FastEthernet0/12': 10,
     'FastEthernet0/14': 11,
     'FastEthernet0/20': 1 }

У функции должен быть один параметр config_filename, который ожидает
как аргумент имя конфигурационного файла.

Проверить работу функции на примере файла config_sw2.txt

Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# ===== Решение =====

def get_int_vlan_map(config_filename):
    access = {}
    trunk = {}
    current = None
    access_mode = False
    vlan = None

    with open(config_filename) as f:
        for line in f:
            line = line.rstrip()

            if line.startswith("interface"):
                if current and access_mode:
                    access[current] = vlan if vlan is not None else 1
                current = line.split()[1]
                access_mode = False
                vlan = None
            elif "switchport mode access" in line:
                access_mode = True
            elif "switchport access vlan" in line:
                vlan = int(line.split()[-1])
            elif "switchport trunk allowed vlan" in line:
                vlans = line.split()[-1].split(",")
                trunk[current] = [int(vlan_number) for vlan_number in vlans]

    if current and access_mode:
        access[current] = vlan if vlan is not None else 1

    return access, trunk


from pprint import pprint

pprint(get_int_vlan_map("config_sw2.txt"), width=100)
