# -*- coding: utf-8 -*-
"""
Вспомогательный модуль для сохранения схемы топологии в PNG.

Модуль использует только Pillow и не зависит от graphviz.
"""

# Импортируем модуль математики для расчета координат по кругу
import math
# Импортируем модуль для работы с путями и папками
import os

# Импортируем классы Pillow для создания и рисования изображения
from PIL import Image, ImageDraw, ImageFont

# Задаем ширину итогового изображения
WIDTH = 1200
# Задаем высоту итогового изображения
HEIGHT = 760

# Заранее заданные координаты устройств для читаемой схемы
POSITIONS = {
    "R1": (160, 380),
    "R2": (520, 150),
    "SW2": (900, 150),
    "SW1": (560, 380),
    "R6": (900, 380),
    "R3": (520, 620),
    "R4": (200, 660),
    "R5": (840, 620),
}


# Функция загружает шрифт с поддержкой кириллицы или стандартный шрифт
def _load_font(size, bold=False):
    """Загружает шрифт с поддержкой кириллицы или стандартный шрифт."""
    # Список возможных файлов шрифтов для разных систем
    # Проверяем, нужен ли жирный шрифт
    if bold:
        # Список жирных шрифтов для разных систем
        candidates = [
            r"C:\Windows\Fonts\arialbd.ttf",
            r"C:\Windows\Fonts\DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    # Если нужен обычный шрифт
    else:
        # Список обычных шрифтов для разных систем
        candidates = [
            r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\DejaVuSans.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    # Возвращаем первый найденный шрифт нужного размера
    for path in candidates:
        # Проверяем, что файл шрифта существует
        if os.path.exists(path):
            # Загружаем найденный шрифт нужного размера
            return ImageFont.truetype(path, size)
    # Если файлы шрифтов не найдены, используем стандартный шрифт
    return ImageFont.load_default()


# Функция рисует подпись интерфейса с белым фоном для читаемости
def _draw_label(draw, text, xy, font):
    """Рисует подпись интерфейса с белым фоном для читаемости."""
    # Вычисляем границы текста
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    # Вычисляем ширину текста
    text_width = right - left
    # Вычисляем высоту текста
    text_height = bottom - top
    # Вычисляем координату левого верхнего угла подписи
    x = xy[0] - text_width / 2
    # Вычисляем координату левого верхнего угла подписи по вертикали
    y = xy[1] - text_height / 2
    # Рисуем белую подложку под текст
    draw.rounded_rectangle(
        [x - 4, y - 2, x + text_width + 4, y + text_height + 2],
        radius=4,
        fill="#ffffff",
        outline="#d0d7de",
    )
    # Рисуем сам текст подписи
    draw.text((x - left, y - top), text, font=font, fill="#24292f")


# Функция возвращает точку на линии соединения для подписи интерфейса
def _link_label_point(start, end, ratio):
    """Возвращает точку на линии соединения для подписи интерфейса."""
    # Линейно интерполируем координату между началом и концом линии
    x = start[0] + (end[0] - start[0]) * ratio
    # Линейно интерполируем координату по вертикали
    y = start[1] + (end[1] - start[1]) * ratio
    # Возвращаем точку в виде кортежа
    return (x, y)


# Функция сохраняет схему топологии в PNG файл
def save_topology_png(topology_dict, output_filename="img/topology.png"):
    """Сохраняет схему топологии в PNG файл."""
    # Создаем светлое изображение заданного размера
    image = Image.new("RGB", (WIDTH, HEIGHT), "#f6f8fa")
    # Создаем объект для рисования
    draw = ImageDraw.Draw(image)
    # Загружаем шрифт заголовка
    title_font = _load_font(26, bold=True)
    # Загружаем шрифт имен устройств
    node_font = _load_font(20, bold=True)
    # Загружаем шрифт подписей интерфейсов
    label_font = _load_font(13)
    # Загружаем шрифт пояснения к схеме
    legend_font = _load_font(15)

    # Собираем все устройства из ключей и значений словаря
    nodes = set()
    # Перебираем соединения топологии
    for (device_a, _), (device_b, _) in topology_dict.items():
        # Добавляем первое устройство
        nodes.add(device_a)
        # Добавляем второе устройство
        nodes.add(device_b)

    # Копируем известные координаты устройств
    positions = dict(POSITIONS)
    # Определяем устройства без заранее заданных координат
    unknown = [node for node in nodes if node not in positions]
    # Располагаем неизвестные устройства по кругу
    for index, node in enumerate(unknown):
        # Вычисляем угол для равномерного размещения по кругу
        angle = 2 * 3.14159 * index / max(len(unknown), 1)
        # Вычисляем координату по горизонтали
        x = WIDTH / 2 + 380 * math.cos(angle)
        # Вычисляем координату по вертикали
        y = HEIGHT / 2 + 250 * math.sin(angle)
        # Сохраняем координаты устройства
        positions[node] = (x, y)

    # Рисуем заголовок схемы
    draw.text((40, 30), "Сетевая топология (задание 11.2a)", font=title_font, fill="#0b2545")
    # Рисуем пояснение к цветам устройств
    draw.text(
        (40, 70),
        "Синий - коммутатор, зеленый - маршрутизатор",
        font=legend_font,
        fill="#57606a",
    )

    # Рисуем соединения между устройствами
    for (device_a, intf_a), (device_b, intf_b) in topology_dict.items():
        # Получаем координаты первого устройства
        point_a = positions[device_a]
        # Получаем координаты второго устройства
        point_b = positions[device_b]
        # Рисуем линию соединения
        draw.line([point_a, point_b], fill="#8c959f", width=3)
        # Рисуем подпись интерфейса первого устройства
        _draw_label(
            draw,
            intf_a,
            _link_label_point(point_a, point_b, 0.28),
            label_font,
        )
        # Рисуем подпись интерфейса второго устройства
        _draw_label(
            draw,
            intf_b,
            _link_label_point(point_b, point_a, 0.28),
            label_font,
        )

    # Рисуем прямоугольники с именами устройств
    for node in sorted(nodes):
        # Получаем координаты устройства
        x, y = positions[node]
        # Задаем ширину прямоугольника устройства
        box_width = 110
        # Задаем высоту прямоугольника устройства
        box_height = 52
        # Выбираем цвет для коммутатора или маршрутизатора
        color = "#1f6feb" if node.startswith("SW") else "#2da44e"
        # Рисуем прямоугольник устройства
        draw.rounded_rectangle(
            [
                x - box_width / 2,
                y - box_height / 2,
                x + box_width / 2,
                y + box_height / 2,
            ],
            radius=12,
            fill=color,
            outline="#0b2545",
            width=2,
        )
        # Вычисляем границы текста с именем устройства
        left, top, right, bottom = draw.textbbox((0, 0), node, font=node_font)
        # Вычисляем ширину текста
        text_width = right - left
        # Вычисляем высоту текста
        text_height = bottom - top
        # Рисуем имя устройства по центру прямоугольника
        draw.text(
            (x - text_width / 2 - left, y - text_height / 2 - top),
            node,
            font=node_font,
            fill="#ffffff",
        )

    # Создаем папку для файла, если ее еще нет
    directory = os.path.dirname(output_filename)
    # Проверяем, что папка указана
    if directory:
        # Создаем папку вместе с родительскими каталогами
        os.makedirs(directory, exist_ok=True)
    # Сохраняем изображение в файл
    image.save(output_filename)
