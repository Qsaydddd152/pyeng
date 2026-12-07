# -*- coding: utf-8 -*-
"""
Задание 17.3a

Создать функцию generate_topology_from_cdp, которая обрабатывает вывод
команды show cdp neighbor из нескольких файлов и записывает итоговую
топологию в один словарь.

Функция generate_topology_from_cdp должна быть создана с параметрами:
* list_of_files - список файлов из которых надо считать вывод команды sh cdp neighbor
* save_to_filename - имя файла в формате YAML, в который сохранится топология.
 * значение по умолчанию - None. По умолчанию, топология не сохраняется в файл
 * топология сохраняется только, если save_to_filename как аргумент указано имя файла

Функция должна возвращать словарь, который описывает соединения между устройствами,
независимо от того сохраняется ли топология в файл.

Структура словаря должна быть такой:
{'R4': {'Fa 0/1': {'R5': 'Fa 0/1'},
        'Fa 0/2': {'R6': 'Fa 0/0'}},
 'R5': {'Fa 0/1': {'R4': 'Fa 0/1'}},
 'R6': {'Fa 0/0': {'R4': 'Fa 0/2'}}}

Интерфейсы должны быть записаны с пробелом. То есть, так Fa 0/0, а не так Fa0/0.

Проверить работу функции generate_topology_from_cdp на списке файлов:
* sh_cdp_n_sw1.txt
* sh_cdp_n_r1.txt
* sh_cdp_n_r2.txt
* sh_cdp_n_r3.txt
* sh_cdp_n_r4.txt
* sh_cdp_n_r5.txt
* sh_cdp_n_r6.txt

Проверить работу параметра save_to_filename и записать итоговый словарь
в файл topology.yaml. Он понадобится в следующем задании.

"""

# -*- coding: utf-8 -*-

import yaml  # подключаем модуль yaml
import glob  # подключаем модуль glob
from task_17_3 import parse_sh_cdp_neighbors  # импортируем нужные имена из модуля task_17_3


def generate_topology_from_cdp(list_of_files, save_to_filename=None):  # объявляем функцию generate_topology_from_cdp
    topology = {}  # создаем словарь topology
    for filename in list_of_files:  # перебираем элементы
        with open(filename) as f:  # открываем файл
            topology.update(parse_sh_cdp_neighbors(f.read()))  # обновляем данные в topology
    if save_to_filename:  # проверяем условие
        with open(save_to_filename, "w") as f_out:  # открываем файл
            yaml.dump(topology, f_out, default_flow_style=False)  # вызываем yaml.dump
    return topology  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    f_list = glob.glob("sh_cdp_n_*")  # вызываем glob.glob и сохраняем результат в f_list
    print(generate_topology_from_cdp(f_list, save_to_filename="topology.yaml"))  # выводим результат
