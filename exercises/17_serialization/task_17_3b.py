# -*- coding: utf-8 -*-
"""
Задание 17.3b

Создать функцию transform_topology, которая преобразует топологию в формат подходящий
для функции draw_topology.

Функция ожидает как аргумент имя файла в формате YAML, в котором хранится топология.

Функция должна считать данные из YAML файла, преобразовать их соответственно,
чтобы функция возвращала словарь такого вида:
    {('R4', 'Fa 0/1'): ('R5', 'Fa 0/1'),
     ('R4', 'Fa 0/2'): ('R6', 'Fa 0/0')}

Функция transform_topology должна не только менять формат представления топологии,
но и удалять "дублирующиеся" соединения (их лучше всего видно на схеме, которую
генерирует функция draw_topology из файла draw_network_graph.py).
Тут "дублирующиеся" соединения, это ситуация когда в словаре есть два соединения:
    ("R1", "Eth0/0"): ("SW1", "Eth0/1")
    ("SW1", "Eth0/1"): ("R1", "Eth0/0")

Из-за того что один и тот же линк описывается дважды, на схеме будут лишние соединения.
Задача оставить только один из этих линков в итоговом словаре, не важно какой.

Проверить работу функции на файле topology.yaml (должен быть создан в задании 17.3a).
На основании полученного словаря надо сгенерировать изображение топологии
с помощью функции draw_topology.
Не копировать код функции draw_topology из файла draw_network_graph.py.

Результат должен выглядеть так же, как схема в файле task_17_3b_topology.svg

При этом:
* Интерфейсы должны быть записаны с пробелом Fa 0/0
* Расположение устройств на схеме может быть другим
* Соединения должны соответствовать схеме
* На схеме не должно быть "дублирующихся" линков


> Для выполнения этого задания, должен быть установлен graphviz:
> apt-get install graphviz

> И модуль python для работы с graphviz:
> pip install graphviz

"""

# -*- coding: utf-8 -*-

import yaml  # подключаем модуль yaml
from draw_network_graph import draw_topology  # импортируем нужные имена из модуля draw_network_graph


def transform_topology(topology_filename):  # объявляем функцию transform_topology
    with open(topology_filename) as f:  # открываем файл
        raw_topology = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в raw_topology

    formatted_topology = {}  # создаем словарь formatted_topology
    for l_device, peer in raw_topology.items():  # перебираем элементы
        for l_int, remote in peer.items():  # перебираем элементы
            r_device, r_int = list(remote.items())[0]  # выполняем эту строку
            if not (r_device, r_int) in formatted_topology:  # проверяем условие
                formatted_topology[(l_device, l_int)] = (r_device, r_int)  # создаем кортеж formatted_topology
    return formatted_topology  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    formatted_topology = transform_topology("topology.yaml")  # вызываем transform_topology и сохраняем результат в formatted_topology
    try:  # пробуем отрисовать схему
        draw_topology(formatted_topology)  # вызываем draw_topology
    except Exception as err:  # обрабатываем ошибку отрисовки
        print("Не удалось отрисовать схему:", err)  # выводим сообщение об ошибке
