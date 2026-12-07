# -*- coding: utf-8 -*-
"""
Задание 20.1

Создать функцию generate_config.

Параметры функции:
* template - путь к файлу с шаблоном (например, "templates/for.txt")
* data_dict - словарь со значениями, которые надо подставить в шаблон

Функция должна возвращать строку с конфигурацией, которая была сгенерирована.

Проверить работу функции на шаблоне templates/for.txt
и данных из файла data_files/for.yml.

Важный нюанс: надо получить каталог из параметра template и использовать его, нельзя
указывать текущий каталог в FileSystemLoader - то есть НЕ надо делать так FileSystemLoader(".").
Указание текущего каталога, сломает работу других заданий/тестов.
"""

# -*- coding: utf-8 -*-

import os  # подключаем модуль os
from jinja2 import Environment, FileSystemLoader  # импортируем нужные имена из модуля jinja2
import yaml  # подключаем модуль yaml


def generate_config(template, data_dict):  # объявляем функцию generate_config
    templ_dir, templ_file = os.path.split(template)  # выполняем эту строку
    env = Environment(  # вызываем Environment и сохраняем результат в env
        loader=FileSystemLoader(templ_dir), trim_blocks=True, lstrip_blocks=True  # вызываем FileSystemLoader и сохраняем результат в loader
    )  # выполняем эту строку
    templ = env.get_template(templ_file)  # вызываем env.get_template и сохраняем результат в templ
    return templ.render(data_dict)  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    data_file = "data_files/for.yml"  # формируем строку и сохраняем в data_file
    template_file = "templates/for.txt"  # формируем строку и сохраняем в template_file
    with open(data_file) as f:  # открываем файл
        data = yaml.safe_load(f)  # вызываем yaml.safe_load и сохраняем результат в data
    print(generate_config(template_file, data))  # выводим результат
