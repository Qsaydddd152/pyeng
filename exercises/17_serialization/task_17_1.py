# -*- coding: utf-8 -*-
"""
Задание 17.1

Создать функцию write_dhcp_snooping_to_csv, которая обрабатывает вывод
команды show dhcp snooping binding из разных файлов и записывает обработанные
данные в csv файл.

Аргументы функции:
* filenames - список с именами файлов с выводом show dhcp snooping binding
* output - имя файла в формате csv, в который будет записан результат

Функция ничего не возвращает.

Например, если как аргумент был передан список с одним файлом sw3_dhcp_snooping.txt:
MacAddress          IpAddress        Lease(sec)  Type           VLAN  Interface
------------------  ---------------  ----------  -------------  ----  --------------------
00:E9:BC:3F:A6:50   100.1.1.6        76260       dhcp-snooping   3    FastEthernet0/20
00:E9:22:11:A6:50   100.1.1.7        76260       dhcp-snooping   3    FastEthernet0/21
Total number of bindings: 2

В итоговом csv файле должно быть такое содержимое:
switch,mac,ip,vlan,interface
sw3,00:E9:BC:3F:A6:50,100.1.1.6,3,FastEthernet0/20
sw3,00:E9:22:11:A6:50,100.1.1.7,3,FastEthernet0/21

Первый столбец в csv файле имя коммутатора надо получить из имени файла,
остальные - из содержимого в файлах.

Проверить работу функции на содержимом файлов sw1_dhcp_snooping.txt,
sw2_dhcp_snooping.txt, sw3_dhcp_snooping.txt.

"""

# -*- coding: utf-8 -*-

import csv  # подключаем модуль csv
import re  # подключаем модуль re
import glob  # подключаем модуль glob


def write_dhcp_snooping_to_csv(filenames, output):  # объявляем функцию write_dhcp_snooping_to_csv
    regex = r"(\S+) +(\S+) +\d+ +\S+ +(\d+) +(\S+)"  # сохраняем значение в regex
    with open(output, "w", newline="") as dest:  # открываем файл
        writer = csv.writer(dest)  # вызываем csv.writer и сохраняем результат в writer
        writer.writerow(["switch", "mac", "ip", "vlan", "interface"])  # вызываем writer.writerow
        for filename in filenames:  # перебираем элементы
            switch = re.search("([^/]+)_dhcp_snooping.txt", filename).group(1)  # вызываем re.search и сохраняем результат в switch
            with open(filename) as f:  # открываем файл
                for line in f:  # перебираем элементы
                    match = re.search(regex, line)  # вызываем re.search и сохраняем результат в match
                    if match:  # проверяем условие
                        writer.writerow([switch, *match.groups()])  # вызываем writer.writerow


if __name__ == "__main__":  # выполняем код только при запуске файла
    sh_dhcp_snoop_files = glob.glob("*_dhcp_snooping.txt")  # вызываем glob.glob и сохраняем результат в sh_dhcp_snoop_files
    print(sh_dhcp_snoop_files)  # выводим результат
    write_dhcp_snooping_to_csv(sh_dhcp_snoop_files, "example_csv.csv")  # вызываем write_dhcp_snooping_to_csv
