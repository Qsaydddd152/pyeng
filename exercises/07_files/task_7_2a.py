# -*- coding: utf-8 -*-
"""
Задание 7.2a

Сделать копию скрипта задания 7.2.

Дополнить скрипт: Скрипт не должен выводить на стандартрый поток вывода команды,
в которых содержатся слова из списка ignore.

При этом скрипт также не должен выводить строки, которые начинаются на !.

Проверить работу скрипта на конфигурационном файле config_sw1.txt.
Имя файла передается как аргумент скрипту.

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""

ignore = ["duplex", "alias", "configuration"]

# ===== Решение =====

import sys

filename = sys.argv[1]

with open(filename) as f:
    for line in f:
        if line.startswith("!") or not line.strip():
            continue

        skip = False
        for word in ignore:
            if word in line:
                skip = True

        if not skip:
            print(line.rstrip())
