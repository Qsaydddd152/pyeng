# -*- coding: utf-8 -*-
"""
Задание 21.2

Сделать шаблон TextFSM для обработки вывода sh ip dhcp snooping binding
и записать его в файл templates/sh_ip_dhcp_snooping.template

Вывод команды находится в файле output/sh_ip_dhcp_snooping.txt.

Шаблон должен обрабатывать и возвращать значения таких столбцов:
* mac - такого вида 00:04:A3:3E:5B:69
* ip - такого вида 10.1.10.6
* vlan - 10
* intf - FastEthernet0/10

Проверить работу шаблона с помощью функции parse_command_output из задания 21.1.
"""

# -*- coding: utf-8 -*-

from task_21_1 import parse_command_output  # импортируем функцию parse_command_output из модуля task_21_1


if __name__ == "__main__":  # выполняем код только при запуске файла
    with open("output/sh_ip_dhcp_snooping.txt") as show:  # открываем файл
        output = show.read()  # вызываем show.read и сохраняем результат в output
    result = parse_command_output("templates/sh_ip_dhcp_snooping.template", output)  # вызываем parse_command_output и сохраняем результат в result
    print(result)  # выводим результат

# templates/sh_ip_dhcp_snooping.template
"""
Value mac (\S+)
Value ip (\S+)
Value vlan (\d+)
Value intf (\S+)


Start
  ^${mac}\s+${ip}\s+\d+\s+\S+\s+${vlan}\s+${intf} -> Record
"""
