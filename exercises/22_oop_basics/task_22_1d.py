# -*- coding: utf-8 -*-

"""
Задание 22.1d

Изменить класс Topology из задания 22.1c

Добавить метод add_link, который добавляет указанное соединение, если его еще
 нет в топологии.
Если соединение существует, вывести сообщение "Такое соединение существует",
Если одна из сторон есть в топологии, вывести сообщение
"Соединение с одним из портов существует"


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

In [9]: t.add_link(('R1', 'Eth0/4'), ('R7', 'Eth0/0'))

In [10]: t.topology
Out[10]:
{('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
 ('R1', 'Eth0/4'): ('R7', 'Eth0/0'),
 ('R2', 'Eth0/0'): ('SW1', 'Eth0/2'),
 ('R2', 'Eth0/1'): ('SW2', 'Eth0/11'),
 ('R3', 'Eth0/0'): ('SW1', 'Eth0/3'),
 ('R3', 'Eth0/1'): ('R4', 'Eth0/0'),
 ('R3', 'Eth0/2'): ('R5', 'Eth0/0')}

In [11]: t.add_link(('R1', 'Eth0/4'), ('R7', 'Eth0/0'))
Такое соединение существует

In [12]: t.add_link(('R1', 'Eth0/4'), ('R7', 'Eth0/5'))
Соединение с одним из портов существует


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
        if from_port in self.topology and self.topology[from_port] == to_port:  # проверяем условие
            del self.topology[from_port]  # удаляем объект
        elif to_port in self.topology and self.topology[to_port] == from_port:  # проверяем дополнительное условие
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

    def add_link(self, src, dest):  # объявляем функцию add_link
        keys_and_values = set(self.topology.keys()) | set(self.topology.values())  # вызываем set и сохраняем результат в keys_and_values
        if self.topology.get(src) == dest or self.topology.get(dest) == src:  # проверяем условие
            print("Such a connection already exists")  # выводим результат
        elif src in keys_and_values or dest in keys_and_values:  # проверяем дополнительное условие
            print("A link to one of the ports exists")  # выводим результат
        else:  # иначе выполняем эту ветку
            self.topology[src] = dest  # выполняем эту строку
