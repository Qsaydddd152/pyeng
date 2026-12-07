# -*- coding: utf-8 -*-
"""
Задание 9.2

Создать функцию generate_trunk_config, которая генерирует
конфигурацию для trunk-портов.

У функции должны быть такие параметры:

- intf_vlan_mapping: ожидает как аргумент словарь с соответствием интерфейс-VLANы
  такого вида:
    {'FastEthernet0/1': [10, 20],
     'FastEthernet0/2': [11, 30],
     'FastEthernet0/4': [17]}
- trunk_template: ожидает как аргумент шаблон конфигурации trunk-портов в виде
  списка команд (список trunk_mode_template)

Функция должна возвращать список команд с конфигурацией на основе указанных портов
и шаблона trunk_mode_template. В конце строк в списке не должно быть символа
перевода строки.

Проверить работу функции на примере словаря trunk_config
и списка команд trunk_mode_template.
Если предыдущая проверка прошла успешно, проверить работу функции еще раз
на словаре trunk_config_2 и убедится, что в итоговом списке правильные номера
интерфейсов и вланов.


Пример итогового списка (перевод строки после каждого элемента сделан
для удобства чтения):
[
'interface FastEthernet0/1',
'switchport mode trunk',
'switchport trunk native vlan 999',
'switchport trunk allowed vlan 10,20,30',
'interface FastEthernet0/2',
'switchport mode trunk',
'switchport trunk native vlan 999',
'switchport trunk allowed vlan 11,30',
...]


Ограничение: Все задания надо выполнять используя только пройденные темы.
"""

# Шаблон команд для настройки порта в режиме trunk
trunk_mode_template = [
    "switchport mode trunk",
    "switchport trunk native vlan 999",
    "switchport trunk allowed vlan",
]

# Первый словарь с соответствием интерфейс - список VLAN
trunk_config = {
    "FastEthernet0/1": [10, 20, 30],
    "FastEthernet0/2": [11, 30],
    "FastEthernet0/4": [17],
}

# Второй словарь с соответствием интерфейс - список VLAN для проверки
trunk_config_2 = {
    "FastEthernet0/11": [120, 131],
    "FastEthernet0/15": [111, 130],
    "FastEthernet0/14": [117],
}

# ===== Решение =====

# Функция генерирует конфигурацию для trunk-портов
def generate_trunk_config(intf_vlan_mapping, trunk_template):
    # Создаем пустой список для итоговых команд
    result = []
    # Перебираем пары интерфейс - список VLAN
    for intf, vlans in intf_vlan_mapping.items():
        # Добавляем команду перехода в режим интерфейса
        result.append(f"interface {intf}")
        # Перебираем команды шаблона trunk-порта
        for command in trunk_template:
            # Проверяем, что команда задает список разрешенных VLAN
            if command.endswith("allowed vlan"):
                # Преобразуем номера VLAN в строки и объединяем через запятую
                vlan_line = ",".join(str(vlan) for vlan in vlans)
                # Добавляем к команде строку с номерами VLAN
                result.append(f"{command} {vlan_line}")
            # Для всех остальных команд шаблона
            else:
                # Добавляем команду без изменений
                result.append(command)
    # Возвращаем готовый список команд
    return result


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Выводим конфигурацию для словаря trunk_config
    print("\n".join(generate_trunk_config(trunk_config, trunk_mode_template)))
