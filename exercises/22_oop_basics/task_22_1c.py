# -*- coding: utf-8 -*-

"""
Задание 22.1c

Изменить класс Topology из задания 22.1b.

Добавить метод delete_node, который удаляет все соединения с указаным устройством.

Если такого устройства нет, выводится сообщение "Такого устройства нет".

Создание топологии
In [1]: t = Topology(topology_example)

In [2]: t.topology
Out[2]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

Удаление устройства:
In [3]: t.delete_node('SW1')

In [4]: t.topology
Out[4]:
{('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

Если такого устройства нет, выводится сообщение:
In [5]: t.delete_node('SW1')
Такого устройства нет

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

    def delete_link(self, from_port, to_port):  # объявляем функцию delete_link
        if self.topology.get(from_port) == to_port:  # проверяем условие
            del self.topology[from_port]  # удаляем объект
        elif self.topology.get(to_port) == from_port:  # проверяем дополнительное условие
            del self.topology[to_port]  # удаляем объект
        else:  # иначе выполняем эту ветку
            print("There is no such link")  # выводим результат

    def delete_node(self, node):  # объявляем функцию delete_node
        original_size = len(self.topology)  # вызываем len и сохраняем результат в original_size
        for src, dest in list(self.topology.items()):  # перебираем элементы
            if node in src or node in dest:  # проверяем условие
                del self.topology[src]  # удаляем объект
        if original_size == len(self.topology):  # проверяем условие
            print("There is no such device")  # выводим результат
