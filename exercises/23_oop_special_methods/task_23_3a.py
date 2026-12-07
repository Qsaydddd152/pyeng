# -*- coding: utf-8 -*-

"""
Задание 23.3a

В этом задании надо сделать так, чтобы экземпляры класса Topology
были итерируемыми объектами.
Основу класса Topology можно взять из любого задания 22.1x или задания 23.3.

После создания экземпляра класса, экземпляр должен работать как итерируемый объект.
На каждой итерации должен возвращаться кортеж, который описывает одно соединение.
Порядок вывода соединений может быть любым.


Пример работы класса:

In [1]: top = Topology(topology_example)

In [2]: for link in top:
   ...:     print(link)
   ...:
(('R1', 'Eth0/0'), ('SW1', 'Eth0/1'))
(('R2', 'Eth0/0'), ('SW1', 'Eth0/2'))
(('R2', 'Eth0/1'), ('SW2', 'Eth0/11'))
(('R3', 'Eth0/0'), ('SW1', 'Eth0/3'))
(('R3', 'Eth0/1'), ('R4', 'Eth0/0'))
(('R3', 'Eth0/2'), ('R5', 'Eth0/0'))


Проверить работу класса.
"""

# -*- coding: utf-8 -*-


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
        return Topology({**self.topology, **other.topology})  # возвращаем результат

    def __iter__(self):  # объявляем функцию __iter__
        return iter(self.topology.items())  # возвращаем результат
