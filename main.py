import os
import shutil
from datetime import date
from tqdm import tqdm
from telegram import send_mes_telebot
from pprint import pprint

def get_file(dir, n):
    """
    Запрос списка файлов и получение самых новых по дате
    :param dir:директория
           n: количество возвращаемых файлов
    :return: список самых свежим файлов
    """
    files = os.listdir(dir)  # Получаем список файлов
    files_date = {}
    for file in files:
        date = os.path.getctime(f'{dir}{file}') # Получаем дату создания файла
        files_date[file] = date
    res = sorted(files_date.items(), key=lambda pair: pair[1], reverse=True)[:n] # сортировка самых новых файлов
    return res

def copy_file(files_backup, dir_backup, dir_copy):
    """
    Копирование файлов на внешний диск
    :param files_backup: файлы которые копируем
    :param dir_backup: директория откуда копируем
    :param dir_copy: директория куда копируем
    """
    files_copying = []
    for file_backup in tqdm(files_backup):
        source = f'{dir_backup}\\{file_backup[0]}'  # файл который копируем
        destination = f'{dir_copy}\\{f}\\{file_backup[0]}'  # место куда копируем
        shutil.copy(source, destination)  # функция копирования
        files_copying.append(file_backup[0])
    return files_copying

if __name__ == '__main__':
    directory_backup = 'z:\\' # директория бэкапов
    directory_copy = 'd:\\' # внешний диск
    os.chdir(directory_copy) # меняем рабочую директорию
    now = date.today() # определяем текущую дату
    f = now.strftime("%Y-%m-%d") # преобразуем текущую дату в строку
    os.mkdir(f) # создаем директорию с именем текущей даты
    files_bak = get_file(directory_backup, 8)
    name_files = copy_file(files_bak, directory_backup, directory_copy)
    chat_id = '-4830979095'
    send_mes_telebot(f'Файлы {name_files} скопированы на внешний носитель', chat_id)
    # print(name_files)