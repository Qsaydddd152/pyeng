# -*- coding: utf-8 -*-
"""
Задание 9.1a

Сделать копию функции generate_access_config из задания 9.1.

Дополнить скрипт: ввести дополнительный параметр, который контролирует будет ли
настроен port-security
 * имя параметра 'psecurity'
 * значение по умолчанию None
 * для настройки port-security, как значение надо передать список команд
   port-security (находятся в списке port_security_template)

Функция должна возвращать список всех портов в режиме access с конфигурацией
на основе шаблона access_mode_template и шаблона port_security_template,
если он был передан.
В конце строк в списке не должно быть символа перевода строки.


Проверить работу функции на примере словаря access_config, с генерацией конфигурации
port-security и без.

Пример вызова функции:
print(generate_access_config(access_config, access_mode_template))
print(generate_access_config(access_config, access_mode_template, port_security_template))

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

# Шаблон команд для настройки port-security на порту
port_security_template = [
    "switchport port-security maximum 2",
    "switchport port-security violation restrict",
    "switchport port-security",
]

# Словарь с соответствием интерфейс - VLAN для проверки
access_config = {"FastEthernet0/12": 10, "FastEthernet0/14": 11, "FastEthernet0/16": 17}

# ===== Решение =====

# Функция генерирует конфигурацию access-портов с необязательным port-security
def generate_access_config(intf_vlan_mapping, access_template, psecurity=None):
    # Создаем пустой список для итоговых команд
    result = []
    # Перебираем пары интерфейс - VLAN из словаря
    for intf, vlan in intf_vlan_mapping.items():
        # Добавляем команду перехода в режим интерфейса
        result.append(f"interface {intf}")
        # Перебираем команды шаблона access-порта
        for command in access_template:
            # Проверяем, что команда задает номер access VLAN
            if command.endswith("access vlan"):
                # Добавляем к команде номер VLAN
                result.append(f"{command} {vlan}")
            # Для всех остальных команд шаблона
            else:
                # Добавляем команду без изменений
                result.append(command)
        # Если передан шаблон port-security
        if psecurity:
            # Добавляем все команды port-security в конец списка
            result.extend(psecurity)
    # Возвращаем готовый список команд
    return result


# Демонстрация работы функции при запуске файла напрямую
if __name__ == "__main__":
    # Выводим конфигурацию без port-security
    print("\n".join(generate_access_config(access_config, access_mode_template)))
    # Выводим конфигурацию с port-security
    print("\n".join(generate_access_config(access_config, access_mode_template, port_security_template)))
