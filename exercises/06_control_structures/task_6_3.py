# -*- coding: utf-8 -*-
"""
Задание 6.3

В скрипте сделан генератор конфигурации для access-портов.
Сделать аналогичный генератор конфигурации для портов trunk.

В транках ситуация усложняется тем, что VLANов может быть много, и надо понимать,
что с ними делать (добавлять, удалять, перезаписывать).

Поэтому в соответствии каждому порту стоит список и первый (нулевой) элемент списка
указывает как воспринимать номера VLAN, которые идут дальше.

Пример значения и соответствующей команды:
* ['add', '10', '20'] - команда switchport trunk allowed vlan add 10,20
* ['del', '17'] - команда switchport trunk allowed vlan remove 17
* ['only', '11', '30'] - команда switchport trunk allowed vlan 11,30

Задача для портов 0/1, 0/2, 0/4, 0/5, 0/7:
- сгенерировать конфигурацию на основе шаблона trunk_template
- с учетом ключевых слов add, del, only

Код не должен привязываться к конкретным номерам портов. То есть,
если в словаре trunk будут другие номера интерфейсов, код должен работать.

Для данных в словаре trunk_template вывод на
стандартный поток вывода должен быть таким:
interface FastEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan add 10,20
interface FastEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 11,30
interface FastEthernet0/4
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan remove 17
interface FastEthernet0/5
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan add 10,21
interface FastEthernet0/7
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 30


Ограничение: Все задания надо выполнять используя только пройденные темы.
На стандартный поток вывода надо выводить только команды trunk настройки,
а access закомментировать.
"""

access_template = [  # создаем список access_template
    "switchport mode access",  # передаем очередной элемент
    "switchport access vlan",  # передаем очередной элемент
    "spanning-tree portfast",  # передаем очередной элемент
    "spanning-tree bpduguard enable",  # передаем очередной элемент
]  # выполняем эту строку

trunk_template = [  # создаем список trunk_template
    "switchport trunk encapsulation dot1q",  # передаем очередной элемент
    "switchport mode trunk",  # передаем очередной элемент
    "switchport trunk allowed vlan",  # передаем очередной элемент
]  # выполняем эту строку

access = {"0/12": "10", "0/14": "11", "0/16": "17", "0/17": "150"}  # создаем словарь access
trunk = {  # создаем словарь trunk
    "0/1": ["add", "10", "20"],  # передаем очередной элемент
    "0/2": ["only", "11", "30"],  # передаем очередной элемент
    "0/4": ["del", "17"],  # передаем очередной элемент
    "0/5": ["add", "10", "21"],  # передаем очередной элемент
    "0/7": ["only", "30"],  # передаем очередной элемент
}  # выполняем эту строку

# for intf, vlan in access.items():
#     print("interface FastEthernet" + intf)
#     for command in access_template:
#         if command.endswith("access vlan"):
#             print(f" {command} {vlan}")
#         else:
#             print(f" {command}")


# ===== Решение =====

for intf, vlan in trunk.items():  # перебираем элементы
    print("interface FastEthernet" + intf)  # выводим результат
    for command in trunk_template:  # перебираем элементы
        if command.endswith("allowed vlan"):  # проверяем условие
            if vlan[0] == "add":  # проверяем условие
                print(f" {command} add {','.join(vlan[1:])}")  # выводим результат
            elif vlan[0] == "del":  # проверяем дополнительное условие
                print(f" {command} remove {','.join(vlan[1:])}")  # выводим результат
            else:  # иначе выполняем эту ветку
                print(f" {command} {','.join(vlan[1:])}")  # выводим результат
        else:  # иначе выполняем эту ветку
            print(f" {command}")  # выводим результат
