# -*- coding: utf-8 -*-

"""
Задание 23.1

В этом задании необходимо создать класс IPAddress.

При создании экземпляра класса, как аргумент передается IP-адрес и маска,
а также должна выполняться проверка корректности адреса и маски:
* Адрес считается корректно заданным, если он:
   - состоит из 4 чисел разделенных точкой
   - каждое число в диапазоне от 0 до 255
* маска считается корректной, если это число в диапазоне от 8 до 32 включительно

Если маска или адрес не прошли проверку, необходимо сгенерировать
исключение ValueError с соответствующим текстом (вывод ниже).

Также, при создании класса, должны быть созданы два атрибута экземпляра:
ip и mask, в которых содержатся адрес и маска, соответственно.

Пример создания экземпляра класса:
In [1]: ip = IPAddress('10.1.1.1/24')

Атрибуты ip и mask
In [2]: ip1 = IPAddress('10.1.1.1/24')

In [3]: ip1.ip
Out[3]: '10.1.1.1'

In [4]: ip1.mask
Out[4]: 24

Проверка корректности адреса (traceback сокращен)
In [5]: ip1 = IPAddress('10.1.1/24')
---------------------------------------------------------------------------
...
ValueError: Incorrect IPv4 address

Проверка корректности маски (traceback сокращен)
In [6]: ip1 = IPAddress('10.1.1.1/240')
---------------------------------------------------------------------------
...
ValueError: Incorrect mask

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
