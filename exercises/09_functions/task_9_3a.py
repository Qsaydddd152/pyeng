# -*- coding: utf-8 -*-
"""
Задание 9.3a

Сделать копию функции get_int_vlan_map из задания 9.3.

Дополнить функцию: добавить поддержку конфигурации, когда настройка access-порта
выглядит так:
    interface FastEthernet0/20
        switchport mode access
        duplex auto

То есть, порт находится в VLAN 1

В таком случае, в словарь портов должна добавляться информация, что порт в VLAN 1
Пример словаря:
    {'FastEthernet0/12': 10,
     'FastEthernet0/14': 11,
     'FastEthernet0/20': 1 }

У функции должен быть один параметр config_filename, который ожидает
как аргумент имя конфигурационного файла.

Проверить работу функции на примере файла config_sw2.txt

Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# ===== Решение =====

# Функция разбирает конфигурацию и учитывает access-порты без VLAN
def get_int_vlan_map(config_filename):
    # Создаем словарь для access-портов
    access = {}
    # Создаем словарь для trunk-портов
    trunk = {}
    # Здесь храним имя текущего интерфейса
    current = None
    # Флаг показывает, что текущий интерфейс в режиме access
    access_mode = False
    # Здесь храним номер VLAN текущего access-порта
    vlan = None

    # Открываем конфигурационный файл для чтения
    with open(config_filename) as f:
        # Перебираем строки файла
        for line in f:
            # Удаляем символ перевода строки в конце
            line = line.rstrip()

            # Если строка описывает новый интерфейс
            if line.startswith("interface"):
                # Если предыдущий интерфейс был в режиме access
                if current and access_mode:
                    # Сохраняем VLAN или VLAN 1 по умолчанию
                    access[current] = vlan if vlan is not None else 1
                # Запоминаем имя нового интерфейса
                current = line.split()[1]
                # Сбрасываем флаг режима access
                access_mode = False
                # Сбрасываем номер VLAN
                vlan = None
            # Если строка включает режим access
            elif "switchport mode access" in line:
                # Отмечаем, что интерфейс в режиме access
                access_mode = True
            # Если строка задает access VLAN
            elif "switchport access vlan" in line:
                # Запоминаем номер VLAN
                vlan = int(line.split()[-1])
            # Если строка задает разрешенные VLAN для trunk
            elif "switchport trunk allowed vlan" in line:
                # Разбиваем список VLAN по запятой
                vlans = line.split()[-1].split(",")
                # Сохраняем список чисел VLAN для текущего интерфейса
                trunk[current] = [int(vlan_number) for vlan_number in vlans]

    # Обрабатываем последний интерфейс в файле
    if current and access_mode:
        # Сохраняем VLAN или VLAN 1 по умолчанию
        access[current] = vlan if vlan is not None else 1

    # Возвращаем кортеж из двух словарей
    return access, trunk


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Импортируем pprint для удобного вывода словарей
    from pprint import pprint

    # Выводим результат разбора файла config_sw2.txt
    pprint(get_int_vlan_map("config_sw2.txt"), width=100)
