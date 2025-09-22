import os
import shutil
from datetime import date
from tqdm import tqdm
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

def copy_file():
    pass

if __name__ == '__main__':
    directory_backup = 'z:\\' # директория бэкапов
    # directory_backup = '\\192.168.11.160\\backup_bd\\backup\\'
    directory_copy = 'd:\\' # внешний диск
    os.chdir(directory_copy) # меняем рабочую директорию
    now = date.today() # определяем текущую дату
    f = now.strftime("%Y-%m-%d") # преобразуем текущую дату в строку
    os.mkdir(f) # создаем директорию с именем текущей даты
    files = get_file(directory_backup, 1)
    for file in tqdm(files):
    # for file in files:
        source = f'{directory_backup}\\{file[0]}' # файл который копируем
        destination = f'{directory_copy}\\{f}\\{file[0]}' # место куда копируем
        shutil.copy(source, destination) # функция копирования
    # print(files)