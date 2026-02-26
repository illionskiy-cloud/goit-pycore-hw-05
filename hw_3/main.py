import sys
from pathlib import Path
from typing import Dict
from collections import Counter
from tabulate import tabulate

# Недостатнью аргументів
if len(sys.argv) < 2:
    print('Введіть шлях до файлу логів')
    sys.exit()

# Забагато аргументів
if len(sys.argv) > 3:
    print("Забагато аргументів")
    print('Синтаксис: <назва скрипта> <шлях до файлу логів> <рівнь(опціонально)>')
    sys.exit()

file_path = Path(sys.argv[1])                  

# Файл не існує
if not file_path.exists():
    print(f"Файл не знайдено")
    sys.exit()

# Це не файл
if not file_path.is_file():
    print(f"{file_path} не є файлом")
    sys.exit()

# для парсингу рядків логу
def parse_log_line(line: str) -> dict:
    line = line.strip().split(" ", maxsplit=3) # Розділення рядка на 3 частини
    # Створення словника з відповідними ключами
    log_info: Dict[str, str] = {
    "date": line[0],
    "time": line[1],
    "level": line[2],
    "message": line[3]
    }
    return log_info

# для завантаження логів з файлу
def load_logs(file_path: str) -> list:
    try:
        with open(file_path, 'r', encoding="utf-8") as file:
            
            logs = []
            for line in file.readlines():
                logs.append(parse_log_line(line))
            return logs
    # Обробка помилок
    except FileNotFoundError:
        print(f"Файл не знайдено")
        sys.exit()
    except UnicodeDecodeError:
        print(f"Некоректне кодування")
        sys.exit()

# для фільтрації логів за рівнем
def filter_logs_by_level(logs: list, level: str) -> list:
    
    logs_level = list(filter(lambda x: x['level'] == level, logs))
    return logs_level

logs = load_logs(file_path)

# для підрахунку записів за рівнем логування
def count_logs_by_level(logs: list) -> dict:
  
    levels = [log['level'] for log in logs]
    counter = Counter(levels)
         
    counts: Dict[str, int] = {
    "INFO": counter["INFO"],
    "DEBUG": counter["DEBUG"],
    "ERROR": counter["ERROR"],
    "WARNING": counter["WARNING"]
    }

    return counts

count_logs_by_level(logs)    

# форматує та виводить результати
def display_log_counts(counts: dict):

    # Створення таблиці
    headers = ["Рівень логування", "Кількість"]    
    table = [[key, value] for key, value in counts.items()]
    (print(tabulate(table, headers, tablefmt="presto")))

    # Виведення за рівнем логування
    if len(sys.argv) == 3:
        level = sys.argv[2].upper()
        # Пошук рдків за рівнем
        matches = [log for log in logs if log['level'] == level]
        if matches:
            print(f'\nДеталі логів для рівня "{level}":')
            for log in matches:
                print(f"{log['date']} {log['time']} {log['message']}")
        else:
            print(f"Не знайдено логів для '{level}'")
          
counts = count_logs_by_level(logs)
display_log_counts(counts)    


# python main.py logfile.log ERROR