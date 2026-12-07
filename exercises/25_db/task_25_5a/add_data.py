import glob  # подключаем модуль glob
import sqlite3  # подключаем модуль sqlite3
import re  # подключаем модуль re
import os  # подключаем модуль os
from pprint import pprint  # импортируем нужные имена из модуля pprint
from datetime import timedelta, datetime  # импортируем нужные имена из модуля datetime

import yaml  # подключаем модуль yaml


def parse_dhcp_snoop(filename):  # объявляем функцию parse_dhcp_snoop
    regex = re.compile(r"(\S+) +(\S+) +\d+ +\S+ +(\d+) +(\S+)")  # вызываем re.compile и сохраняем результат в regex
    hostname = re.search(r"(\w+)_dhcp_snooping.txt", filename).group(1)  # вызываем re.search и сохраняем результат в hostname
    with open(filename) as f:  # открываем файл
        result = [match.groups() + (hostname,) for match in regex.finditer(f.read())]  # создаем список result
    return result  # возвращаем результат


def add_data(connection, query, data):  # объявляем функцию add_data
    for row in data:  # перебираем элементы
        try:  # пробуем выполнить код
            with connection:  # используем контекстный менеджер
                connection.execute(query, row)  # вызываем connection.execute
        except sqlite3.IntegrityError as err:  # обрабатываем исключение
            print("При добавлении данных:", row, "Возникла ошибка:", err)  # выводим результат


def add_sw_data(db_name, sw_data_file):  # объявляем функцию add_sw_data
    connection = sqlite3.connect(db_name)  # вызываем sqlite3.connect и сохраняем результат в connection
    query_switches = "insert into switches values (?,?)"  # формируем строку и сохраняем в query_switches
    with open(sw_data_file) as f:  # открываем файл
        switches = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в switches
        sw_data = list(switches["switches"].items())  # вызываем list и сохраняем результат в sw_data
        add_data(connection, query_switches, sw_data)  # вызываем add_data
    connection.close()  # вызываем connection.close


def remove_old_records(conn):  # объявляем функцию remove_old_records
    now = datetime.today().replace(microsecond=0)  # вызываем datetime.today и сохраняем результат в now
    week_ago = str(now - timedelta(days=7))  # вызываем str и сохраняем результат в week_ago
    query = "delete from dhcp where last_active < ?"  # формируем строку и сохраняем в query
    conn.execute(query, (week_ago,))  # вызываем conn.execute
    conn.commit()  # вызываем conn.commit


def add_dhcp_data(db_name, data_files):  # объявляем функцию add_dhcp_data
    connection = sqlite3.connect(db_name)  # вызываем sqlite3.connect и сохраняем результат в connection
    remove_old_records(connection)  # вызываем remove_old_records
    connection.execute("update dhcp set active = 0")  # вызываем connection.execute
    query = "replace into dhcp values (?, ?, ?, ?, ?, ?, datetime('now'))"  # формируем строку и сохраняем в query
    for filename in data_files:  # перебираем элементы
        result = parse_dhcp_snoop(filename)  # вызываем parse_dhcp_snoop и сохраняем результат в result
        updated_result = [row + (1,) for row in result]  # создаем список updated_result
        add_data(connection, query, updated_result)  # вызываем add_data
    connection.close()  # вызываем connection.close


if __name__ == "__main__":  # выполняем код только при запуске файла
    db_filename = "dhcp_snooping.db"  # формируем строку и сохраняем в db_filename
    # dhcp_snoop_files = glob.glob('sw*_dhcp_snooping.txt')
    dhcp_snoop_files = glob.glob("new_data/sw*_dhcp_snooping.txt")  # вызываем glob.glob и сохраняем результат в dhcp_snoop_files

    db_exists = os.path.exists(db_filename)  # вызываем os.path.exists и сохраняем результат в db_exists
    if db_exists:  # проверяем условие
        # add_sw_data(db_filename, 'switches.yml')
        add_dhcp_data(db_filename, dhcp_snoop_files)  # вызываем add_dhcp_data
    else:  # иначе выполняем эту ветку
        print("База данных не существует. Перед добавлением данных ее надо создать")  # выводим результат
