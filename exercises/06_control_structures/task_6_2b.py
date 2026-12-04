# -*- coding: utf-8 -*-
"""
Задание 6.2b

Сделать копию скрипта задания 6.2a.

Дополнить скрипт: Если адрес был введен неправильно, запросить адрес снова.

Если адрес задан неправильно, выводить сообщение: 'Неправильный IP-адрес'
Сообщение "Неправильный IP-адрес" должно выводиться только один раз,
даже если несколько пунктов выше не выполнены.

Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# ===== Решение =====

while True:
    ip = input("Введите IP-адрес в формате 10.0.1.1: ")
    octets = ip.split(".")

    correct_ip = True
    if len(octets) != 4:
        correct_ip = False
    else:
        for octet in octets:
            if not octet.isdigit() or not 0 <= int(octet) <= 255:
                correct_ip = False

    if correct_ip:
        break
    print("Неправильный IP-адрес")

first_octet = int(octets[0])
if ip == "255.255.255.255":
    print("local broadcast")
elif ip == "0.0.0.0":
    print("unassigned")
elif 1 <= first_octet <= 223:
    print("unicast")
elif 224 <= first_octet <= 239:
    print("multicast")
else:
    print("unused")
