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

with open("ospf.txt") as f:
    for line in f:
        route = line.split()
        prefix = route[1]
        ad_metric = route[2].strip("[]")
        next_hop = route[4].rstrip(",")
        last_update = route[5].rstrip(",")
        outbound = route[6]

        print(f"{'Prefix':22}{prefix}")
        print(f"{'AD/Metric':22}{ad_metric}")
        print(f"{'Next-Hop':22}{next_hop}")
        print(f"{'Last update':22}{last_update}")
        print(f"{'Outbound Interface':22}{outbound}")
