import os  # подключаем модуль os
import sqlite3  # подключаем модуль sqlite3


def create_db(db_name, schema):  # объявляем функцию create_db
    db_exists = os.path.exists(db_name)  # вызываем os.path.exists и сохраняем результат в db_exists
    if db_exists:  # проверяем условие
        print("База данных существует")  # выводим результат
        return  # возвращаем результат
    print("Создаю базу данных...")  # выводим результат
    with open(schema, "r") as f:  # открываем файл
        schema_f = f.read()  # вызываем f.read и сохраняем результат в schema_f
        connection = sqlite3.connect(db_name)  # вызываем sqlite3.connect и сохраняем результат в connection
        connection.executescript(schema_f)  # вызываем connection.executescript
        connection.close()  # вызываем connection.close


if __name__ == "__main__":  # выполняем код только при запуске файла
    db_filename = "dhcp_snooping.db"  # формируем строку и сохраняем в db_filename
    schema_filename = "dhcp_snooping_schema.sql"  # формируем строку и сохраняем в schema_filename
    create_db(db_filename, schema_filename)  # вызываем create_db
