# -*- coding: utf-8 -*-
"""
Задание 9.1

Создать функцию generate_access_config, которая генерирует конфигурацию
для access-портов.

Функция ожидает такие аргументы:

- словарь с соответствием интерфейс-VLAN такого вида:
    {'FastEthernet0/12': 10,
     'FastEthernet0/14': 11,
     'FastEthernet0/16': 17}
- шаблон конфигурации access-портов в виде списка команд (список access_mode_template)

Функция должна возвращать список всех портов в режиме access с конфигурацией
на основе шаблона access_mode_template. В конце строк в списке не должно быть
символа перевода строки.

В этом задании заготовка для функции уже сделана и надо только продолжить писать
само тело функции.


Пример итогового списка (перевод строки после каждого элемента сделан
для удобства чтения):
[
'interface FastEthernet0/12',
'switchport mode access',
'switchport access vlan 10',
'switchport nonegotiate',
'spanning-tree portfast',
'spanning-tree bpduguard enable',
'interface FastEthernet0/17',
'switchport mode access',
'switchport access vlan 150',
'switchport nonegotiate',
'spanning-tree portfast',
'spanning-tree bpduguard enable',
...]

Проверить работу функции на примере словаря access_config
и списка команд access_mode_template.
Если предыдущая проверка прошла успешно, проверить работу функции еще раз на словаре
access_config_2 и убедиться, что в итоговом списке правильные номера интерфейсов
и вланов.

Ограничение: Все задания надо выполнять используя только пройденные темы.

"""

# Шаблон команд для настройки порта в режиме access
access_mode_template = [
    "switchport mode access",
    "switchport access vlan",
    "switchport nonegotiate",
    "spanning-tree portfast",
    "spanning-tree bpduguard enable",
]

# Первый словарь с соответствием интерфейс - VLAN
access_config = {"FastEthernet0/12": 10, "FastEthernet0/14": 11, "FastEthernet0/16": 17}

# Второй словарь с соответствием интерфейс - VLAN для дополнительной проверки
access_config_2 = {
    "FastEthernet0/03": 100,
    "FastEthernet0/07": 101,
    "FastEthernet0/09": 107,
}


# Функция генерирует конфигурацию для access-портов
def generate_access_config(intf_vlan_mapping, access_template):
    """
    intf_vlan_mapping - словарь с соответствием интерфейс-VLAN такого вида:
        {'FastEthernet0/12':10,
         'FastEthernet0/14':11,
         'FastEthernet0/16':17}
    access_template - список команд для порта в режиме access

    Возвращает список всех портов в режиме access с конфигурацией на основе шаблона
    """

    # Создаем пустой список для итоговых команд
    result = []
    # Перебираем пары интерфейс - VLAN из словаря
    for intf, vlan in intf_vlan_mapping.items():
        # Добавляем команду перехода в режим интерфейса
        result.append(f"interface {intf}")
        # Перебираем команды шаблона для access-порта
        for command in access_template:
            # Проверяем, что команда задает номер access VLAN
            if command.endswith("access vlan"):
                # Добавляем к команде номер VLAN
                result.append(f"{command} {vlan}")
            # Для всех остальных команд шаблона
            else:
                # Добавляем команду без изменений
                result.append(command)
    # Возвращаем готовый список команд
    return result


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Выводим конфигурацию для словаря access_config
    print("\n".join(generate_access_config(access_config, access_mode_template)))
