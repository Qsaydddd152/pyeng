# -*- coding: utf-8 -*-

"""
Задание 23.1a

Скопировать и изменить класс IPAddress из задания 23.1.

Добавить два строковых представления для экземпляров класса IPAddress.
Как дожны выглядеть строковые представления, надо определить из вывода ниже:

Создание экземпляра
In [5]: ip1 = IPAddress('10.1.1.1/24')

In [6]: str(ip1)
Out[6]: 'IP address 10.1.1.1/24'

In [7]: print(ip1)
IP address 10.1.1.1/24

In [8]: ip1
Out[8]: IPAddress('10.1.1.1/24')

In [9]: ip_list = []

In [10]: ip_list.append(ip1)

In [11]: ip_list
Out[11]: [IPAddress('10.1.1.1/24')]

In [12]: print(ip_list)
[IPAddress('10.1.1.1/24')]

"""

# -*- coding: utf-8 -*-


import ipaddress  # подключаем модуль ipaddress


class IPAddress:  # создаем класс IPAddress
    def __init__(self, ipaddress):  # объявляем функцию __init__
        ip, mask = ipaddress.split("/")  # выполняем эту строку
        self._check_ip(ip)  # вызываем self._check_ip
        self._check_mask(mask)  # вызываем self._check_mask
        self.ip, self.mask = ip, int(mask)  # выполняем эту строку

    def _check_ip(self, ip):  # объявляем функцию _check_ip
        octets = ip.split(".")  # вызываем ip.split и сохраняем результат в octets
        correct_octets = [  # создаем список correct_octets
            octet for octet in octets if octet.isdigit() and 0 <= int(octet) <= 255  # выполняем эту строку
        ]  # выполняем эту строку
        if len(octets) == 4 and len(correct_octets) == 4:  # проверяем условие
            return True  # возвращаем результат
        else:  # иначе выполняем эту ветку
            raise ValueError("Incorrect IPv4 address")  # выбрасываем исключение

    def _check_mask(self, mask):  # объявляем функцию _check_mask
        if mask.isdigit() and 8 <= int(mask) <= 32:  # проверяем условие
            return True  # возвращаем результат
        else:  # иначе выполняем эту ветку
            raise ValueError("Incorrect mask")  # выбрасываем исключение

    def __str__(self):  # объявляем функцию __str__
        return f"IP address {self.ip}/{self.mask}"  # возвращаем результат

    def __repr__(self):  # объявляем функцию __repr__
        return f"IPAddress('{self.ip}/{self.mask}')"  # возвращаем результат
