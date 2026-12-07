# -*- coding: utf-8 -*-

"""
Задание 23.3

Скопировать и изменить класс Topology из задания 22.1x.

Добавить метод, который позволит выполнять сложение двух экземпляров класса Topology.
В результате сложения должен возвращаться новый экземпляр класса Topology.

Создание двух топологий:

In [1]: t1 = Topology(topology_example)

In [2]: t1.topology
Out[2]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

In [3]: topology_example2 = {('R1', 'Eth0/4'): ('R7', 'Eth0/0'),
                             ('R1', 'Eth0/6'): ('R9', 'Eth0/0')}

In [4]: t2 = Topology(topology_example2)

In [5]: t2.topology
Out[5]: {('R1', 'Eth0/4'): ('R7', 'Eth0/0'), ('R1', 'Eth0/6'): ('R9', 'Eth0/0')}

Суммирование топологий:

In [6]: t3 = t1+t2

In [7]: t3.topology
Out[7]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R1', 'Eth0/4'): ('R7', 'Eth0/0'),
 ('R1', 'Eth0/6'): ('R9', 'Eth0/0'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

Проверка, что исходные топологии не изменились:

In [9]: t1.topology
Out[9]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

In [10]: t2.topology
Out[10]: {('R1', 'Eth0/4'): ('R7', 'Eth0/0'), ('R1', 'Eth0/6'): ('R9', 'Eth0/0')}
"""

# -*- coding: utf-8 -*-


topology_example = {  # создаем словарь topology_example
    ("R1", "Eth0/0"): ("SW1", "Eth0/1"),  # передаем очередной элемент
    ("R2", "Eth0/0"): ("SW1", "Eth0/2"),  # передаем очередной элемент
    ("R2", "Eth0/1"): ("SW2", "Eth0/11"),  # передаем очередной элемент
    ("R3", "Eth0/0"): ("SW1", "Eth0/3"),  # передаем очередной элемент
    ("R3", "Eth0/1"): ("R4", "Eth0/0"),  # передаем очередной элемент
    ("R3", "Eth0/2"): ("R5", "Eth0/0"),  # передаем очередной элемент
    ("SW1", "Eth0/1"): ("R1", "Eth0/0"),  # передаем очередной элемент
    ("SW1", "Eth0/2"): ("R2", "Eth0/0"),  # передаем очередной элемент
    ("SW1", "Eth0/3"): ("R3", "Eth0/0"),  # передаем очередной элемент
}  # выполняем эту строку

topology_example2 = {  # создаем словарь topology_example2
    ("R1", "Eth0/4"): ("R7", "Eth0/0"),  # передаем очередной элемент
    ("R1", "Eth0/6"): ("R9", "Eth0/0"),  # передаем очередной элемент
}  # выполняем эту строку


class Topology:  # создаем класс Topology
    def __init__(self, topology_dict):  # объявляем функцию __init__
        self.topology = self._normalize(topology_dict)  # сохраняем значение в атрибут self.topology

    def _normalize(self, topology_dict):  # объявляем функцию _normalize
        normalized_topology = {}  # создаем словарь normalized_topology
        for box, neighbor in topology_dict.items():  # перебираем элементы
            if not neighbor in normalized_topology:  # проверяем условие
                normalized_topology[box] = neighbor  # сохраняем значение в normalized_topology
        return normalized_topology  # возвращаем результат

    def __add__(self, other):  # объявляем функцию __add__
        copy_topology = self.topology.copy()  # вызываем self.topology.copy и сохраняем результат в copy_topology
        copy_topology.update(other.topology)  # обновляем данные в copy_topology
        return Topology(copy_topology)  # возвращаем результат

    # second version
    def __add__(self, other):  # объявляем функцию __add__
        return Topology({**self.topology, **other.topology})  # возвращаем результат
