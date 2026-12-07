import sqlite3  # подключаем модуль sqlite3
import sys  # подключаем модуль sys

from tabulate import tabulate  # импортируем нужные имена из модуля tabulate


def print_data_in_rows(data, active=True):  # объявляем функцию print_data_in_rows
    data = list(data)  # вызываем list и сохраняем результат в data
    if data:  # проверяем условие
        print("\n{active} записи:\n".format(active="Активные" if active else "Неактивные"))  # выводим результат
        print(tabulate(data))  # выводим результат


def get_data_by_key_value(db_name, key, value):  # объявляем функцию get_data_by_key_value
    keys = "mac ip vlan interface switch".split()  # формируем строку и сохраняем в keys
    if key not in keys:  # проверяем условие
        print("Этот параметр не поддерживается.")  # выводим результат
        print("Допустимые значения параметра: {}".format(", ".join(keys)))  # выводим результат
        return  # возвращаем результат
    conn = sqlite3.connect(db_filename)  # вызываем sqlite3.connect и сохраняем результат в conn
    query = "select * from dhcp where {} = ? and active = ?".format(key)  # формируем строку и сохраняем в query

    print("\nИнформация об устройствах с параметрами:", key, value)  # выводим результат
    for active in (1, 0):  # перебираем элементы
        result = conn.execute(query, (value, active))  # вызываем conn.execute и сохраняем результат в result
        print_data_in_rows(result, active)  # вызываем print_data_in_rows
    conn.close()  # вызываем conn.close


def get_all_data(db_name):  # объявляем функцию get_all_data
    print("В таблице dhcp есть такие записи:")  # выводим результат
    query = "select * from dhcp where active = ?"  # формируем строку и сохраняем в query
    conn = sqlite3.connect(db_name)  # вызываем sqlite3.connect и сохраняем результат в conn
    for active in (1, 0):  # перебираем элементы
        result = conn.execute(query, (active,))  # вызываем conn.execute и сохраняем результат в result
        print_data_in_rows(result, active)  # вызываем print_data_in_rows
    conn.close()  # вызываем conn.close


def parse_args(db_name, args):  # объявляем функцию parse_args
    if len(args) == 0:  # проверяем условие
        get_all_data(db_filename)  # вызываем get_all_data
    elif len(args) == 2:  # проверяем дополнительное условие
        key, value = args  # выполняем эту строку
        get_data_by_key_value(db_filename, key, value)  # вызываем get_data_by_key_value
    else:  # иначе выполняем эту ветку
        print("Введите два аргумента или ни одного")  # выводим результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    db_filename = "dhcp_snooping.db"  # формируем строку и сохраняем в db_filename
    args = sys.argv[1:]  # сохраняем значение в args
    parse_args(db_filename, args)  # вызываем parse_args
