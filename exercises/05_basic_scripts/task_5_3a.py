#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задание 5.3a

Дополнить скрипт из задания 5.3 таким образом, чтобы, в зависимости
от выбранного режима, задавались разные вопросы в запросе о номере
VLANа или списка VLANов:
* для access: 'Введите номер VLAN:'
* для trunk: 'Введите разрешенные VLANы:'

Ограничение: Все задания надо выполнять используя только пройденные темы.
То есть эту задачу можно решить без использования условия if и циклов for/while.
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

prompts = {  # создаем словарь prompts
    "access": "Введите номер VLAN: ",  # передаем очередной элемент
    "trunk": "Введите разрешенные VLANы: ",  # передаем очередной элемент
}  # выполняем эту строку

mode = input("Введите режим работы интерфейса (access/trunk): ")  # запрашиваем данные у пользователя и сохраняем в mode
interface = input("Введите тип и номер интерфейса: ")  # запрашиваем данные у пользователя и сохраняем в interface
vlan = input(prompts[mode])  # запрашиваем данные у пользователя и сохраняем в vlan

templates = {"access": access_template, "trunk": trunk_template}  # создаем словарь templates
print(f"interface {interface}")  # выводим результат
print("\n".join(templates[mode]).format(vlan))  # выводим результат
