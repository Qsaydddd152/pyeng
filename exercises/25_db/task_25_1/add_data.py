import glob  # подключаем модуль glob
import os  # подключаем модуль os
import re  # подключаем модуль re
import sqlite3  # подключаем модуль sqlite3
from pprint import pprint  # импортируем нужные имена из модуля pprint

import yaml  # подключаем модуль yaml


def parse_dhcp_snoop(filename):  # объявляем функцию parse_dhcp_snoop
    regex = re.compile(r"(\S+) +(\S+) +\d+ +\S+ +(\d+) +(\S+)")  # вызываем re.compile и сохраняем результат в regex
    sw = re.search(r"(\w+)_dhcp_snooping.txt", filename).group(1)  # вызываем re.search и сохраняем результат в sw
    with open(filename) as f:  # открываем файл
        result = [match.groups() + (sw,) for match in regex.finditer(f.read())]  # создаем список result
    return result  # возвращаем результат


def add_data(db, query, data):  # объявляем функцию add_data
    connection = sqlite3.connect(db)  # вызываем sqlite3.connect и сохраняем результат в connection
    for row in data:  # перебираем элементы
        try:  # пробуем выполнить код
            with connection:  # используем контекстный менеджер
                connection.execute(query, row)  # вызываем connection.execute
        except sqlite3.IntegrityError as err:  # обрабатываем исключение
            print("При добавлении данных:", row, "Возникла ошибка:", err)  # выводим результат
    connection.close()  # вызываем connection.close


def add_sw_data(db_name, sw_data_file):  # объявляем функцию add_sw_data
    db_exists = os.path.exists(db_name)  # вызываем os.path.exists и сохраняем результат в db_exists
    if not db_exists:  # проверяем условие
        print("База данных не существует. Перед добавлением данных ее надо создать")  # выводим результат
        return  # возвращаем результат
    print("Добавляю данные в таблицу switches...")  # выводим результат
    query_switches = "insert into switches values (?,?)"  # формируем строку и сохраняем в query_switches
    with open(sw_data_file) as f:  # открываем файл
        switches = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в switches
    sw_data = list(switches["switches"].items())  # вызываем list и сохраняем результат в sw_data
    add_data(db_name, query_switches, sw_data)  # вызываем add_data


def add_dhcp_data(db_name, data_files):  # объявляем функцию add_dhcp_data
    db_exists = os.path.exists(db_name)  # вызываем os.path.exists и сохраняем результат в db_exists
    if not db_exists:  # проверяем условие
        print("База данных не существует. Перед добавлением данных ее надо создать")  # выводим результат
        return  # возвращаем результат
    print("Добавляю данные в таблицу dhcp...")  # выводим результат
    query = "insert into dhcp values (?, ?, ?, ?, ?)"  # формируем строку и сохраняем в query
    result = []  # создаем список result
    for filename in data_files:  # перебираем элементы
        result.extend(parse_dhcp_snoop(filename))  # расширяем список result
    add_data(db_name, query, result)  # вызываем add_data


if __name__ == "__main__":  # выполняем код только при запуске файла
    db_filename = "dhcp_snooping.db"  # формируем строку и сохраняем в db_filename
    dhcp_snoop_files = glob.glob("sw*_dhcp_snooping.txt")  # вызываем glob.glob и сохраняем результат в dhcp_snoop_files
    add_sw_data(db_filename, "switches.yml")  # вызываем add_sw_data
    add_dhcp_data(db_filename, dhcp_snoop_files)  # вызываем add_dhcp_data
