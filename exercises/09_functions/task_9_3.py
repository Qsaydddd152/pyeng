# -*- coding: utf-8 -*-
"""
Задание 9.3

Создать функцию get_int_vlan_map, которая обрабатывает конфигурационный
файл коммутатора и возвращает кортеж из двух словарей:
* словарь портов в режиме access, где ключи номера портов,
  а значения access VLAN (числа):
{'FastEthernet0/12': 10,
 'FastEthernet0/14': 11,
 'FastEthernet0/16': 17}

* словарь портов в режиме trunk, где ключи номера портов,
  а значения список разрешенных VLAN (список чисел):
{'FastEthernet0/1': [10, 20],
 'FastEthernet0/2': [11, 30],
 'FastEthernet0/4': [17]}

У функции должен быть один параметр config_filename, который ожидает как аргумент
имя конфигурационного файла.

Проверить работу функции на примере файла config_sw1.txt

Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# ===== Решение =====

# Функция разбирает конфигурацию и возвращает словари access и trunk портов
def get_int_vlan_map(config_filename):
    # Создаем словарь для access-портов
    access = {}
    # Создаем словарь для trunk-портов
    trunk = {}
    # Здесь храним имя текущего интерфейса
    current = None

    # Открываем конфигурационный файл для чтения
    with open(config_filename) as f:
        # Перебираем строки файла
        for line in f:
            # Если строка описывает интерфейс
            if line.startswith("interface"):
                # Запоминаем имя интерфейса
                current = line.split()[1]
            # Если строка задает access VLAN
            elif "switchport access vlan" in line:
                # Сохраняем номер VLAN для текущего интерфейса
                access[current] = int(line.split()[-1])
            # Если строка задает разрешенные VLAN для trunk
            elif "switchport trunk allowed vlan" in line:
                # Разбиваем список VLAN по запятой
                vlans = line.split()[-1].split(",")
                # Сохраняем список чисел VLAN для текущего интерфейса
                trunk[current] = [int(vlan) for vlan in vlans]

    # Возвращаем кортеж из двух словарей
    return access, trunk


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Импортируем pprint для удобного вывода словарей
    from pprint import pprint

    # Выводим результат разбора файла config_sw1.txt
    pprint(get_int_vlan_map("config_sw1.txt"), width=100)
