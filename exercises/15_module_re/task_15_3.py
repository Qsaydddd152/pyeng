# -*- coding: utf-8 -*-
"""
Задание 15.3

Создать функцию convert_ios_nat_to_asa, которая конвертирует правила NAT
из синтаксиса cisco IOS в cisco ASA.

Функция ожидает такие аргументы:
- имя файла, в котором находится правила NAT Cisco IOS
- имя файла, в который надо записать полученные правила NAT для ASA

Функция ничего не возвращает.

Проверить функцию на файле cisco_nat_config.txt.

Пример правил NAT cisco IOS
ip nat inside source static tcp 10.1.2.84 22 interface GigabitEthernet0/1 20022
ip nat inside source static tcp 10.1.9.5 22 interface GigabitEthernet0/1 20023

И соответствующие правила NAT для ASA:
object network LOCAL_10.1.2.84
 host 10.1.2.84
 nat (inside,outside) static interface service tcp 22 20022
object network LOCAL_10.1.9.5
 host 10.1.9.5
 nat (inside,outside) static interface service tcp 22 20023

В файле с правилами для ASA:
- не должно быть пустых строк между правилами
- перед строками "object network" не должны быть пробелы
- перед остальными строками должен быть один пробел

Во всех правилах для ASA интерфейсы будут одинаковыми (inside,outside).
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re


def convert_ios_nat_to_asa(cisco_ios, cisco_asa):  # объявляем функцию convert_ios_nat_to_asa
    regex = (  # создаем кортеж regex
        "tcp (?P<local_ip>\S+) +(?P<lport>\d+) +interface +\S+ (?P<outside_port>\d+)"  # выполняем эту строку
    )  # выполняем эту строку
    asa_template = (  # создаем кортеж asa_template
        "object network LOCAL_{local_ip}\n"  # выполняем эту строку
        " host {local_ip}\n"  # выполняем эту строку
        " nat (inside,outside) static interface service tcp {lport} {outside_port}\n"  # выполняем эту строку
    )  # выполняем эту строку
    with open(cisco_ios) as f, open(cisco_asa, "w") as asa_nat_cfg:  # открываем файл
        data = re.finditer(regex, f.read())  # вызываем re.finditer и сохраняем результат в data
        for match in data:  # перебираем элементы
            asa_nat_cfg.write(asa_template.format(**match.groupdict()))  # вызываем asa_nat_cfg.write


if __name__ == "__main__":  # выполняем код только при запуске файла
    convert_ios_nat_to_asa("cisco_nat_config.txt", "cisco_asa_config.txt")  # вызываем convert_ios_nat_to_asa
