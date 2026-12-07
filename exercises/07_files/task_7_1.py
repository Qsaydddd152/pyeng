# -*- coding: utf-8 -*-
"""
Задание 7.1

Обработать строки из файла ospf.txt и вывести информацию по каждой строке в таком
виде на стандартный поток вывода:

Prefix                10.0.24.0/24
AD/Metric             110/41
Next-Hop              10.0.13.3
Last update           3d18h
Outbound Interface    FastEthernet0/0

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""

# ===== Решение =====

with open("ospf.txt") as f:  # открываем файл
    for line in f:  # перебираем элементы
        route = line.split()  # вызываем line.split и сохраняем результат в route
        prefix = route[1]  # сохраняем значение в prefix
        ad_metric = route[2].strip("[]")  # сохраняем значение в ad_metric
        next_hop = route[4].rstrip(",")  # сохраняем значение в next_hop
        last_update = route[5].rstrip(",")  # сохраняем значение в last_update
        outbound = route[6]  # сохраняем значение в outbound

        print(f"{'Prefix':22}{prefix}")  # выводим результат
        print(f"{'AD/Metric':22}{ad_metric}")  # выводим результат
        print(f"{'Next-Hop':22}{next_hop}")  # выводим результат
        print(f"{'Last update':22}{last_update}")  # выводим результат
        print(f"{'Outbound Interface':22}{outbound}")  # выводим результат
