# -*- coding: utf-8 -*-

"""
Задание 22.1b

Изменить класс Topology из задания 22.1a или 22.1.

Добавить метод delete_link, который удаляет указанное соединение.
Метод должен удалять и "обратное" соединение, если оно есть (ниже пример).

Если такого соединения нет, выводится сообщение "Такого соединения нет".

Создание топологии
In [7]: t = Topology(topology_example)

In [8]: t.topology
Out[8]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

Удаление линка:
In [9]: t.delete_link(('R3', 'Eth0/1'), ('R4', 'Eth0/0'))

In [10]: t.topology
Out[10]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

Удаление "обратного" линка:
в словаре есть запись ``('R3', 'Eth0/2'): ('R5', 'Eth0/0')``, но вызов delete_link
с указанием ключа и значения в обратном порядке, должно удалять соединение:

In [11]: t.delete_link(('R5', 'Eth0/0'), ('R3', 'Eth0/2'))

In [12]: t.topology
Out[12]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3')}

Если такого соединения нет, выводится сообщение:
In [13]: t.delete_link(('R5', 'Eth0/0'), ('R3', 'Eth0/2'))
Такого соединения нет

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
