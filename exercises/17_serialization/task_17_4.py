# -*- coding: utf-8 -*-
"""
Задание 17.4

Создать функцию write_last_log_to_csv.

Аргументы функции:
* source_log - имя файла в формате csv, из которого читаются данные (mail_log.csv)
* output - имя файла в формате csv, в который будет записан результат

Функция ничего не возвращает.

Функция write_last_log_to_csv обрабатывает csv файл mail_log.csv.
В файле mail_log.csv находятся логи изменения имени пользователя. При этом, email
пользователь менять не может, только имя.

Функция write_last_log_to_csv должна отбирать из файла mail_log.csv только
самые свежие записи для каждого пользователя и записывать их в другой csv файл.
В файле output первой строкой должны быть заголовки столбцов,
такие же как в файле source_log.

Для части пользователей запись только одна и тогда в итоговый файл надо записать
только ее.
Для некоторых пользователей есть несколько записей с разными именами.
Например пользователь с email c3po@gmail.com несколько раз менял имя:
C=3PO,c3po@gmail.com,16/12/2019 17:10
C3PO,c3po@gmail.com,16/12/2019 17:15
C-3PO,c3po@gmail.com,16/12/2019 17:24

Из этих трех записей, в итоговый файл должна быть записана только одна - самая свежая:
C-3PO,c3po@gmail.com,16/12/2019 17:24

Для сравнения дат удобно использовать объекты datetime из модуля datetime.
Чтобы упростить работу с датами, создана функция convert_str_to_datetime - она
конвертирует строку с датой в формате 11/10/2019 14:05 в объект datetime.
Полученные объекты datetime можно сравнивать между собой.
Вторая функция convert_datetime_to_str делает обратную операцию - превращает
объект datetime в строку.

Функции convert_str_to_datetime и convert_datetime_to_str использовать не обязательно.

"""

# -*- coding: utf-8 -*-

import csv  # подключаем модуль csv
import datetime  # подключаем модуль datetime


def convert_str_to_datetime(datetime_str):  # объявляем функцию convert_str_to_datetime
    """
    Converts a date string formatted as 11/10/2019 14:05 to a datetime object.
    """
    return datetime.datetime.strptime(datetime_str, "%d/%m/%Y %H:%M")  # возвращаем результат


def convert_datetime_to_str(datetime_obj):  # объявляем функцию convert_datetime_to_str
    """
    Converts a datetime object to a date string in the format 11/10/2019 14:05.
    """
    return datetime.datetime.strftime(datetime_obj, "%d/%m/%Y %H:%M")  # возвращаем результат


def write_last_log_to_csv(source_log, output):  # объявляем функцию write_last_log_to_csv
    with open(source_log) as f:  # открываем файл
        data = list(csv.reader(f))  # вызываем list и сохраняем результат в data
        header = data[0]  # сохраняем значение в header
    result = {}  # создаем словарь result
    sorted_by_date = sorted(data[1:], key=lambda x: convert_str_to_datetime(x[2]))  # вызываем sorted и сохраняем результат в sorted_by_date
    for name, email, date in sorted_by_date:  # перебираем элементы
        result[email] = (name, email, date)  # создаем кортеж result
    with open(output, "w", newline="") as dest:  # открываем файл
        writer = csv.writer(dest)  # вызываем csv.writer и сохраняем результат в writer
        writer.writerow(header)  # вызываем writer.writerow
        for row in result.values():  # перебираем элементы
            writer.writerow(row)  # вызываем writer.writerow


if __name__ == "__main__":  # выполняем код только при запуске файла
    write_last_log_to_csv("mail_log.csv", "example_result.csv")  # вызываем write_last_log_to_csv
