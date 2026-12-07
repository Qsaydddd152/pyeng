#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задание 5.3

Скрипт должен запрашивать у пользователя:
* информацию о режиме интерфейса (access/trunk)
* номере интерфейса (тип и номер, вида Gi0/3)
* номер VLANа (для режима trunk будет вводиться список VLANов)

В зависимости от выбранного режима, на стандартный поток вывода, должна возвращаться
соответствующая конфигурация access или trunk (шаблоны команд находятся в списках
access_template и trunk_template).

При этом, сначала должна идти строка interface и подставлен номер интерфейса, а затем
соответствующий шаблон, в который подставлен номер VLANа (или список VLANов).

Ограничение: Все задания надо выполнять используя только пройденные темы. То есть эту
задачу можно решить без использования условия if и циклов for/while.

Подсказка:
Подводящим к этому заданию было задание 5.1. Чтобы было легче решить это задание,
можно посмотреть на задание 5.1 и разобраться как там получилось
вывести разную информацию в зависимости от ввода пользователя.

Ниже примеры выполнения скрипта, чтобы было проще понять задачу.

Пример выполнения скрипта, при выборе режима access:

$ python task_5_3.py
Введите режим работы интерфейса (access/trunk): access
Введите тип и номер интерфейса: Fa0/6
Введите номер влан(ов): 3

interface Fa0/6
switchport mode access
switchport access vlan 3
switchport nonegotiate
spanning-tree portfast
spanning-tree bpduguard enable

Пример выполнения скрипта, при выборе режима trunk:
$ python task_5_3.py
Введите режим работы интерфейса (access/trunk): trunk
Введите тип и номер интерфейса: Fa0/7
Введите номер влан(ов): 2,3,4,5

interface Fa0/7
switchport trunk encapsulation dot1q
switchport mode trunk
switchport trunk allowed vlan 2,3,4,5
"""

access_template = [  # создаем список access_template
    "switchport mode access",  # передаем очередной элемент
    "switchport access vlan {}",  # передаем очередной элемент
    "switchport nonegotiate",  # передаем очередной элемент
    "spanning-tree portfast",  # передаем очередной элемент
    "spanning-tree bpduguard enable",  # передаем очередной элемент
]  # выполняем эту строку

trunk_template = [  # создаем список trunk_template
    "switchport trunk encapsulation dot1q",  # передаем очередной элемент
    "switchport mode trunk",  # передаем очередной элемент
    "switchport trunk allowed vlan {}",  # передаем очередной элемент
]  # выполняем эту строку

mode = input("Введите режим работы интерфейса (access/trunk): ")  # запрашиваем данные у пользователя и сохраняем в mode
interface = input("Введите тип и номер интерфейса: ")  # запрашиваем данные у пользователя и сохраняем в interface
vlan = input("Введите номер влан(ов): ")  # запрашиваем данные у пользователя и сохраняем в vlan

templates = {"access": access_template, "trunk": trunk_template}  # создаем словарь templates
print(f"interface {interface}")  # выводим результат
print("\n".join(templates[mode]).format(vlan))  # выводим результат
