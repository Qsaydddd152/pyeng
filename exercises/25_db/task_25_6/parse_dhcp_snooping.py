#!/usr/bin/env python
# -*- coding: utf-8 -*-
import argparse  # подключаем модуль argparse
import parse_dhcp_snooping_functions as pds  # подключаем модуль parse_dhcp_snooping_functions as pds

# Default values:
DFLT_DB_NAME = "dhcp_snooping.db"  # формируем строку и сохраняем в DFLT_DB_NAME
DFLT_DB_SCHEMA = "dhcp_snooping_schema.sql"  # формируем строку и сохраняем в DFLT_DB_SCHEMA


def create(args):  # объявляем функцию create
    print("Создаю БД {} со схемой {}".format(args.name, args.schema))  # выводим результат
    pds.create_db(args.name, args.schema)  # вызываем pds.create_db


def add(args):  # объявляем функцию add
    if args.sw_true:  # проверяем условие
        print("Добавляю данные о коммутаторах")  # выводим результат
        pds.add_data_switches(args.db_file, args.filename)  # вызываем pds.add_data_switches
    else:  # иначе выполняем эту ветку
        print("Читаю информацию из файлов\n{}".format(", ".join(args.filename)))  # выводим результат
        print("\nДобавляю данные по DHCP записям в {}".format(args.db_file))  # выводим результат
        pds.add_data(args.db_file, args.filename)  # вызываем pds.add_data


def get(args):  # объявляем функцию get
    if args.key and args.value:  # проверяем условие
        print("Данные из БД: {}".format(args.db_file))  # выводим результат
        print(  # выводим результат
            "Информация об устройствах с параметрами:",  # передаем очередной элемент
            args.key,  # передаем очередной элемент
            args.value,  # передаем очередной элемент
        )  # выполняем эту строку
        pds.get_data(args.db_file, args.key, args.value)  # вызываем pds.get_data
    elif args.key or args.value:  # проверяем дополнительное условие
        print("Введите два аргумента или ни одного\n")  # выводим результат
        print(show_subparser_help("get"))  # выводим результат
    else:  # иначе выполняем эту ветку
        print("В таблице dhcp есть такие записи:")  # выводим результат
        pds.get_all_data(args.db_file)  # вызываем pds.get_all_data


def show_subparser_help(subparser_name):  # объявляем функцию show_subparser_help
    """
    Function returns help message for subparser
    """
    subparsers_actions = [  # создаем список subparsers_actions
        action  # выполняем эту строку
        for action in parser._actions  # перебираем элементы
        if isinstance(action, argparse._SubParsersAction)  # проверяем условие
    ]  # выполняем эту строку
    return subparsers_actions[0].choices[subparser_name].format_help()  # возвращаем результат


parser = argparse.ArgumentParser()  # вызываем argparse.ArgumentParser и сохраняем результат в parser
subparsers = parser.add_subparsers(  # вызываем parser.add_subparsers и сохраняем результат в subparsers
    title="subcommands", description="команды", help="дополнительная информация"  # формируем строку и сохраняем в title
)  # выполняем эту строку

create_parser = subparsers.add_parser("create_db", help="создать новую базу данных")  # вызываем subparsers.add_parser и сохраняем результат в create_parser
create_parser.add_argument("-n", dest="name", default=DFLT_DB_NAME, help="имя БД")  # вызываем create_parser.add_argument
create_parser.add_argument("-s", dest="schema", default=DFLT_DB_SCHEMA, help="схема БД")  # вызываем create_parser.add_argument
create_parser.set_defaults(func=create)  # вызываем create_parser.set_defaults

add_parser = subparsers.add_parser("add", help="добавить данные в БД")  # вызываем subparsers.add_parser и сохраняем результат в add_parser
add_parser.add_argument("filename", nargs="+", help="файл(ы), которые надо добавить")  # вызываем add_parser.add_argument
add_parser.add_argument("--db", dest="db_file", default=DFLT_DB_NAME, help="имя БД")  # вызываем add_parser.add_argument
add_parser.add_argument(  # вызываем add_parser.add_argument
    "-s",  # передаем очередной элемент
    dest="sw_true",  # формируем строку и сохраняем в dest
    action="store_true",  # формируем строку и сохраняем в action
    help=(  # создаем кортеж help
        "если флаг установлен, добавлять "  # выполняем эту строку
        "данные коммутаторов, иначе добавлять DHCP entries"  # выполняем эту строку
    ),  # передаем очередной элемент
)  # выполняем эту строку
add_parser.set_defaults(func=add)  # вызываем add_parser.set_defaults

get_parser = subparsers.add_parser("get", help="отобразить данные из БД")  # вызываем subparsers.add_parser и сохраняем результат в get_parser
get_parser.add_argument("--db", dest="db_file", default=DFLT_DB_NAME, help="имя БД")  # вызываем get_parser.add_argument
get_parser.add_argument(  # вызываем get_parser.add_argument
    "-k",  # передаем очередной элемент
    dest="key",  # формируем строку и сохраняем в dest
    choices=["mac", "ip", "vlan", "interface", "switch"],  # создаем список choices
    help="параметр для поиска записей",  # формируем строку и сохраняем в help
)  # выполняем эту строку
get_parser.add_argument("-v", dest="value", help="значение параметра")  # вызываем get_parser.add_argument
get_parser.add_argument("-a", action="store_true", help="показать все содержимое БД")  # вызываем get_parser.add_argument
get_parser.set_defaults(func=get)  # вызываем get_parser.set_defaults

if __name__ == "__main__":  # выполняем код только при запуске файла
    args = parser.parse_args()  # вызываем parser.parse_args и сохраняем результат в args
    if not vars(args):  # проверяем условие
        parser.print_usage()  # вызываем parser.print_usage
    else:  # иначе выполняем эту ветку
        args.func(args)  # вызываем args.func
