# -*- coding: utf-8 -*-
"""
Задание 19.1

Создать функцию ping_ip_addresses, которая проверяет пингуются ли IP-адреса.
Проверка IP-адресов должна выполняться параллельно в разных потоках.

Параметры функции ping_ip_addresses:
* ip_list - список IP-адресов
* limit - максимальное количество параллельных потоков (по умолчанию 3)

Функция должна возвращать кортеж с двумя списками:
* список доступных IP-адресов
* список недоступных IP-адресов

Для выполнения задания можно создавать любые дополнительные функции.

Для проверки доступности IP-адреса, используйте ping.

Подсказка о работе с concurrent.futures:
Если необходимо пинговать несколько IP-адресов в разных потоках,
надо создать функцию, которая будет пинговать один IP-адрес,
а затем запустить эту функцию в разных потоках для разных
IP-адресов с помощью concurrent.futures (это надо сделать в функции ping_ip_addresses).
"""

# -*- coding: utf-8 -*-

import subprocess  # подключаем модуль subprocess
from concurrent.futures import ThreadPoolExecutor  # импортируем нужные имена из модуля concurrent.futures


def ping_ip(ip):  # объявляем функцию ping_ip
    result = subprocess.run(["ping", "-c", "3", "-n", ip], stdout=subprocess.DEVNULL)  # вызываем subprocess.run и сохраняем результат в result
    ip_is_reachable = result.returncode == 0  # сохраняем значение в ip_is_reachable
    return ip_is_reachable  # возвращаем результат


def ping_ip_addresses(ip_list, limit=3):  # объявляем функцию ping_ip_addresses
    reachable = []  # создаем список reachable
    unreachable = []  # создаем список unreachable
    with ThreadPoolExecutor(max_workers=limit) as executor:  # используем контекстный менеджер
        results = executor.map(ping_ip, ip_list)  # вызываем executor.map и сохраняем результат в results
    for ip, status in zip(ip_list, results):  # перебираем элементы
        if status:  # проверяем условие
            reachable.append(ip)  # добавляем элемент в список reachable
        else:  # иначе выполняем эту ветку
            unreachable.append(ip)  # добавляем элемент в список unreachable
    return reachable, unreachable  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    print(ping_ip_addresses(["8.8.8.8", "192.168.100.22", "192.168.100.1"]))  # выводим результат
