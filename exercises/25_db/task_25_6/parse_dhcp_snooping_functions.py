# -*- coding: utf-8 -*-

import sqlite3  # подключаем модуль sqlite3
import os  # подключаем модуль os
import re  # подключаем модуль re
from datetime import timedelta, datetime  # импортируем нужные имена из модуля datetime

import yaml  # подключаем модуль yaml
from tabulate import tabulate  # импортируем нужные имена из модуля tabulate


def print_data_in_rows(data, active=True):  # объявляем функцию print_data_in_rows
    data = list(data)  # вызываем list и сохраняем результат в data
    if data:  # проверяем условие
        print("\n{active} записи:\n".format(active="Активные" if active else "Неактивные"))  # выводим результат
        print(tabulate(data))  # выводим результат


def parse_dhcp_snoop(filename):  # объявляем функцию parse_dhcp_snoop
    regex = re.compile(r"(\S+) +(\S+) +\d+ +\S+ +(\d+) +(\S+)")  # вызываем re.compile и сохраняем результат в regex
    hostname = re.search(r"(\w+)_dhcp_snooping.txt", filename).group(1)  # вызываем re.search и сохраняем результат в hostname
    with open(filename) as f:  # открываем файл
        result = [match.groups() + (hostname,) for match in regex.finditer(f.read())]  # создаем список result
    return result  # возвращаем результат


def add_data_to_db(connection, query, data):  # объявляем функцию add_data_to_db
    for row in data:  # перебираем элементы
        try:  # пробуем выполнить код
            with connection:  # используем контекстный менеджер
                connection.execute(query, row)  # вызываем connection.execute
        except sqlite3.IntegrityError as err:  # обрабатываем исключение
            print("При добавлении данных:", row, "Возникла ошибка:", err)  # выводим результат


def get_db_column_names(db_filename):  # объявляем функцию get_db_column_names
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    conn.row_factory = sqlite3.Row  # выполняем эту строку
    cursor = conn.cursor()  # вызываем conn.cursor и сохраняем результат в cursor
    keys = cursor.execute("select * from dhcp").fetchone().keys()  # вызываем cursor.execute и сохраняем результат в keys
    keys.remove("active")  # вызываем keys.remove
    conn.close()  # вызываем conn.close
    return keys  # возвращаем результат


def create_db(db_filename, schema_file):  # объявляем функцию create_db
    if os.path.exists(db_filename):  # проверяем условие
        print("База данных существует")  # выводим результат
        return  # возвращаем результат
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    print("Создаю базу данных...")  # выводим результат
    with open(schema_file) as f:  # открываем файл
        schema = f.read()  # вызываем f.read и сохраняем результат в schema
    conn.executescript(schema)  # вызываем conn.executescript


def add_data_switches(db_filename, sw_info_files):  # объявляем функцию add_data_switches
    if not os.path.exists(db_filename):  # проверяем условие
        print("База данных не существует. Перед добавлением данных ее надо создать")  # выводим результат
        return  # возвращаем результат

    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    query_switches = "insert into switches values (?,?)"  # формируем строку и сохраняем в query_switches
    for sw_file in sw_info_files:  # перебираем элементы
        with open(sw_file) as f:  # открываем файл
            switches = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в switches
        sw_data = list(switches["switches"].items())  # вызываем list и сохраняем результат в sw_data
        add_data_to_db(conn, query_switches, sw_data)  # вызываем add_data_to_db
    conn.close()  # вызываем conn.close


def remove_old_records(conn):  # объявляем функцию remove_old_records
    now = datetime.today().replace(microsecond=0)  # вызываем datetime.today и сохраняем результат в now
    week_ago = str(now - timedelta(days=7))  # вызываем str и сохраняем результат в week_ago
    query = "delete from dhcp where last_active < ?"  # формируем строку и сохраняем в query
    conn.execute(query, (week_ago,))  # вызываем conn.execute
    conn.commit()  # вызываем conn.commit


def add_data(db_filename, data_files):  # объявляем функцию add_data
    if not os.path.exists(db_filename):  # проверяем условие
        print("База данных не существует. Перед добавлением данных ее надо создать")  # выводим результат
        return  # возвращаем результат
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    remove_old_records(conn)  # вызываем remove_old_records
    conn.execute("update dhcp set active = 0")  # вызываем conn.execute
    conn.commit()  # вызываем conn.commit

    query = "replace into dhcp values (?, ?, ?, ?, ?, ?, ?)"  # формируем строку и сохраняем в query
    for filename in data_files:  # перебираем элементы
        result = parse_dhcp_snoop(filename)  # вызываем parse_dhcp_snoop и сохраняем результат в result
        now = str(datetime.today().replace(microsecond=0))  # вызываем str и сохраняем результат в now
        updated_result = (row + (1, now) for row in result)  # создаем кортеж updated_result
        add_data_to_db(conn, query, updated_result)  # вызываем add_data_to_db
    conn.close()  # вызываем conn.close


def get_data(db_filename, key, value):  # объявляем функцию get_data
    keys = "mac ip vlan interface switch".split()  # формируем строку и сохраняем в keys
    if key not in keys:  # проверяем условие
        print("Этот параметр не поддерживается.")  # выводим результат
        print("Допустимые значения параметра: {}".format(", ".join(keys)))  # выводим результат
        return  # возвращаем результат
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    query = "select * from dhcp where {} = ? and active = ?".format(key)  # формируем строку и сохраняем в query

    for active in (1, 0):  # перебираем элементы
        result = conn.execute(query, (value, active))  # вызываем conn.execute и сохраняем результат в result
        print_data_in_rows(result, active)  # вызываем print_data_in_rows
    conn.close()  # вызываем conn.close


def get_all_data(db_filename):  # объявляем функцию get_all_data
    query = "select * from dhcp where active = ?"  # формируем строку и сохраняем в query
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    for active in (1, 0):  # перебираем элементы
        result = conn.execute(query, (active,))  # вызываем conn.execute и сохраняем результат в result
        print_data_in_rows(result, active)  # вызываем print_data_in_rows
    conn.close()  # вызываем conn.close
