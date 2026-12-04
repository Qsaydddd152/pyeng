# -*- coding: utf-8 -*-
"""
Задание 7.2b

Переделать скрипт из задания 7.2a: вместо вывода на стандартный поток вывода,
скрипт должен записать полученные строки в файл

Имена файлов нужно передавать как аргументы скрипту:
 * имя исходного файла конфигурации
 * имя итогового файла конфигурации

При этом, должны быть отфильтрованы строки, которые содержатся в списке ignore
и строки, которые начинаются на '!'.

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""

ignore = ["duplex", "alias", "configuration"]

# ===== Решение =====

import sys

src_filename = sys.argv[1]
dst_filename = sys.argv[2]

with open(src_filename) as src, open(dst_filename, "w") as dst:
    for line in src:
        if line.startswith("!") or not line.strip():
            continue

        skip = False
        for word in ignore:
            if word in line:
                skip = True

        if not skip:
            dst.write(line.rstrip() + "\n")
