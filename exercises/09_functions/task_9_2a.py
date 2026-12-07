# -*- coding: utf-8 -*-
"""
Задание 9.2a

Сделать копию функции generate_trunk_config из задания 9.2

Изменить функцию таким образом, чтобы она возвращала не список команд, а словарь:
- ключи: имена интерфейсов, вида 'FastEthernet0/1'
- значения: список команд, который надо
  выполнить на этом интерфейсе

Проверить работу функции на примере словаря trunk_config и шаблона trunk_mode_template.

Пример итогового словаря, который должна возвращать функция (перевод строки
после каждого элемента сделан для удобства чтения):
{
    "FastEthernet0/1": [
        "switchport mode trunk",
        "switchport trunk native vlan 999",
        "switchport trunk allowed vlan 10,20,30",
    ],
    "FastEthernet0/2": [
        "switchport mode trunk",
        "switchport trunk native vlan 999",
        "switchport trunk allowed vlan 11,30",
    ],
    "FastEthernet0/4": [
        "switchport mode trunk",
        "switchport trunk native vlan 999",
        "switchport trunk allowed vlan 17",
    ],
}

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""


# Шаблон команд для настройки порта в режиме trunk
trunk_mode_template = [
    "switchport mode trunk",
    "switchport trunk native vlan 999",
    "switchport trunk allowed vlan",
]

# Словарь с соответствием интерфейс - список VLAN
trunk_config = {
    "FastEthernet0/1": [10, 20, 30],
    "FastEthernet0/2": [11, 30],
    "FastEthernet0/4": [17],
}

# ===== Решение =====

# Функция возвращает словарь с командами для каждого trunk-интерфейса
def generate_trunk_config(intf_vlan_mapping, trunk_template):
    # Создаем пустой словарь для результата
    result = {}
    # Перебираем пары интерфейс - список VLAN
    for intf, vlans in intf_vlan_mapping.items():
        # Создаем список команд для текущего интерфейса
        commands = []
        # Перебираем команды шаблона trunk-порта
        for command in trunk_template:
            # Проверяем, что команда задает список разрешенных VLAN
            if command.endswith("allowed vlan"):
                # Преобразуем номера VLAN в строки и объединяем через запятую
                vlan_line = ",".join(str(vlan) for vlan in vlans)
                # Добавляем к команде строку с номерами VLAN
                commands.append(f"{command} {vlan_line}")
            # Для всех остальных команд шаблона
            else:
                # Добавляем команду без изменений
                commands.append(command)
        # Сохраняем список команд по имени интерфейса
        result[intf] = commands
    # Возвращаем готовый словарь команд
    return result


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Перебираем интерфейсы и их команды в результате работы функции
    for intf, commands in generate_trunk_config(trunk_config, trunk_mode_template).items():
        # Выводим имя интерфейса
        print(intf)
        # Выводим команды интерфейса с отступом
        print("\n".join(" " + command for command in commands))
