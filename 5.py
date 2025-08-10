from datetime import datetime

def format_birthdate(day, month, year):
  """
  Выводит дату рождения в формате дд мм гггг.

  Args:
    day: День рождения (целое число).
    month: Месяц рождения (целое число).
    year: Год рождения (целое число).
  """
  try:
    birthdate = datetime(year, month, day)
    print(birthdate.strftime("%d %m %Y"))
  except ValueError:
    print("Некорректная дата.")

# Пример использования:
format_birthdate(11, 7, 2025)  # Вывод: 11 07 2025 (для текущей даты)