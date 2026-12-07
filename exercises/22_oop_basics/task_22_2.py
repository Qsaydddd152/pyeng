# -*- coding: utf-8 -*-

"""
Задание 22.2

Создать класс CiscoTelnet, который подключается по Telnet к оборудованию Cisco.

При создании экземпляра класса, должно создаваться подключение Telnet, а также
переход в режим enable.
Класс должен использовать модуль telnetlib для подключения по Telnet.

У класса CiscoTelnet, кроме __init__, должно быть, как минимум, два метода:
* _write_line - принимает как аргумент строку и отправляет на оборудование строку
  преобразованную в байты и добавляет перевод строки в конце. Метод _write_line должен
  использоваться внутри класса.
* send_show_command - принимает как аргумент команду show и возвращает вывод
  полученный с обрудования

Параметры метода __init__:
* ip - IP-адрес
* username - имя пользователя
* password - пароль
* secret - пароль enable

Пример создания экземпляра класса:
In [2]: from task_22_2 import CiscoTelnet

In [3]: r1_params = {
   ...:     'ip': '192.168.100.1',
   ...:     'username': 'cisco',
   ...:     'password': 'cisco',
   ...:     'secret': 'cisco'}
   ...:

In [4]: r1 = CiscoTelnet(**r1_params)

In [5]: r1.send_show_command("sh ip int br")
Out[5]: 'sh ip int br\r\nInterface                  IP-Address      OK? Method Status                Protocol\r\nEthernet0/0                192.168.100.1   YES NVRAM  up                    up      \r\nEthernet0/1                192.168.200.1   YES NVRAM  up                    up      \r\nEthernet0/2                unassigned      YES manual up                    up      \r\nEthernet0/3                192.168.130.1   YES NVRAM  up                    up      \r\nR1#'


Подсказка:
Метод _write_line нужен для того чтобы можно было сократить строку:
self.telnet.write(line.encode("ascii") + b"\n")

до такой:
self._write_line(line)

Он не должен делать ничего другого.
"""

# -*- coding: utf-8 -*-



import time  # подключаем модуль time
import telnetlib  # подключаем модуль telnetlib
import yaml  # подключаем модуль yaml


class CiscoTelnet:  # создаем класс CiscoTelnet
    def __init__(self, ip, username, password, secret):  # объявляем функцию __init__
        self.telnet = telnetlib.Telnet(ip)  # сохраняем значение в атрибут self.telnet
        self.telnet.read_until(b"Username:")  # вызываем self.telnet.read_until
        self._write_line(username)  # вызываем self._write_line
        self.telnet.read_until(b"Password:")  # вызываем self.telnet.read_until
        self._write_line(password)  # вызываем self._write_line
        self._write_line("enable")  # вызываем self._write_line
        self.telnet.read_until(b"Password:")  # вызываем self.telnet.read_until
        self._write_line(secret)  # вызываем self._write_line
        self._write_line("terminal length 0")  # вызываем self._write_line
        time.sleep(1)  # вызываем time.sleep
        self.telnet.read_very_eager()  # вызываем self.telnet.read_very_eager

    def _write_line(self, line):  # объявляем функцию _write_line
        self.telnet.write(line.encode("utf-8") + b"\n")  # вызываем self.telnet.write

    def send_show_command(self, command):  # объявляем функцию send_show_command
        self._write_line(command)  # вызываем self._write_line
        command_output = self.telnet.read_until(b"#").decode("utf-8")  # вызываем self.telnet.read_until и сохраняем результат в command_output
        return command_output  # возвращаем результат


if __name__ == "__main__":  # выполняем код только при запуске файла
    r1_params = {  # создаем словарь r1_params
        "ip": "192.168.100.1",  # передаем очередной элемент
        "username": "cisco",  # передаем очередной элемент
        "password": "cisco",  # передаем очередной элемент
        "secret": "cisco",  # передаем очередной элемент
    }  # выполняем эту строку
    r1 = CiscoTelnet(**r1_params)  # вызываем CiscoTelnet и сохраняем результат в r1
    print(r1.send_show_command("sh ip int br"))  # выводим результат
