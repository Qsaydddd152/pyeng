# -*- coding: utf-8 -*-
"""
Задание 17.2

В этом задании нужно:
* взять содержимое нескольких файлов с выводом команды sh version
* распарсить вывод команды с помощью регулярных выражений
  и получить информацию об устройстве
* записать полученную информацию в файл в CSV формате

Для выполнения задания нужно создать две функции.

Функция parse_sh_version:
* ожидает как аргумент вывод команды sh version одной строкой (не имя файла)
* обрабатывает вывод, с помощью регулярных выражений
* возвращает кортеж из трёх элементов:
 * ios - в формате "12.4(5)T"
 * image - в формате "flash:c2800-advipservicesk9-mz.124-5.T.bin"
 * uptime - в формате "5 days, 3 hours, 3 minutes"

У функции write_inventory_to_csv должно быть два параметра:
 * data_filenames - ожидает как аргумент список имен файлов с выводом sh version
 * csv_filename - ожидает как аргумент имя файла (например, routers_inventory.csv),
   в который будет записана информация в формате CSV
* функция записывает содержимое в файл, в формате CSV и ничего не возвращает


Функция write_inventory_to_csv должна делать следующее:
* обработать информацию из каждого файла с выводом sh version:
 * sh_version_r1.txt, sh_version_r2.txt, sh_version_r3.txt
* с помощью функции parse_sh_version, из каждого вывода должна быть получена
  информация ios, image, uptime
* из имени файла нужно получить имя хоста
* после этого вся информация должна быть записана в CSV файл

В файле routers_inventory.csv должны быть такие столбцы (именно в этом порядке):
* hostname, ios, image, uptime

В скрипте, с помощью модуля glob, создан список файлов, имя которых начинается
на sh_vers. Вы можете раскомментировать строку print(sh_version_files),
чтобы посмотреть содержимое списка.

Кроме того, создан список заголовков (headers), который должен быть записан в CSV.
"""

# -*- coding: utf-8 -*-

import re  # подключаем модуль re
import csv  # подключаем модуль csv
import glob  # подключаем модуль glob


def parse_sh_version(sh_ver_output):  # объявляем функцию parse_sh_version
    regex = (  # создаем кортеж regex
        "Cisco IOS .*? Version (?P<ios>\S+), .*"  # выполняем эту строку
        "uptime is (?P<uptime>[\w, ]+)\n.*"  # выполняем эту строку
        'image file is "(?P<image>\S+)".*'  # выполняем эту строку
    )  # выполняем эту строку
    match = re.search(regex, sh_ver_output, re.DOTALL,)  # вызываем re.search и сохраняем результат в match
    if match:  # проверяем условие
        return match.group("ios", "image", "uptime")  # возвращаем результат


def write_inventory_to_csv(data_filenames, csv_filename):  # объявляем функцию write_inventory_to_csv
    headers = ["hostname", "ios", "image", "uptime"]  # создаем список headers
    with open(csv_filename, "w", newline="") as f:  # открываем файл
        writer = csv.writer(f)  # вызываем csv.writer и сохраняем результат в writer
        writer.writerow(headers)  # вызываем writer.writerow

        for filename in data_filenames:  # перебираем элементы
            hostname = re.search("sh_version_(\S+).txt", filename).group(1)  # вызываем re.search и сохраняем результат в hostname
            with open(filename) as f:  # открываем файл
                parsed_data = parse_sh_version(f.read())  # вызываем parse_sh_version и сохраняем результат в parsed_data
                if parsed_data:  # проверяем условие
                    writer.writerow([hostname] + list(parsed_data))  # вызываем writer.writerow


if __name__ == "__main__":  # выполняем код только при запуске файла
    sh_version_files = glob.glob("sh_vers*")  # вызываем glob.glob и сохраняем результат в sh_version_files
    write_inventory_to_csv(sh_version_files, "routers_inventory.csv")  # вызываем write_inventory_to_csv
