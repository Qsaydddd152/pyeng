# -*- coding: utf-8 -*-
"""
Задание 7.3b

Сделать копию скрипта задания 7.3a.

Переделать скрипт:
- Запросить у пользователя ввод номера VLAN.
- Выводить информацию только по указанному VLAN.

Пример работы скрипта:

Enter VLAN number: 10
10       0a1b.1c80.7000      Gi0/4
10       01ab.c5d0.70d0      Gi0/8

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""

# ===== Решение =====

vlan = input("Enter VLAN number: ")
mac_table = []

with open("CAM_table.txt") as f:
    for line in f:
        parts = line.split()
        if len(parts) == 4 and parts[0].isdigit():
            mac_table.append([int(parts[0]), parts[1], parts[3]])

for vlan_number, mac_address, port in sorted(mac_table):
    if vlan_number == int(vlan):
        print(f"{vlan_number:<9}{mac_address:<18}{port}")
