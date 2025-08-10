from datetime import datetime

def get_day_of_week(date_string):
  """
  Определяет день недели для заданной даты.

  Args:
    date_string: Строка с датой в формате YYYY-MM-DD.

  Returns:
    День недели в виде строки (например, "Понедельник").
    Возвращает None, если формат даты некорректен.
  """
  try:
    date_object = datetime.strptime(date_string, "%Y-%m-%d")
    day_number = date_object.weekday()
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return days[day_number]
  except ValueError:
    return None

# Пример использования
date_str = "2025-08-01"
day = get_day_of_week(date_str)

if day:
  print(f"Для даты {date_str} день недели: {day}")
else:
  print(f"Некорректный формат даты: {date_str}")

date_str = "2024-12-25"
day = get_day_of_week(date_str)
if day:
  print(f"Для даты {date_str} день недели: {day}")
else:
  print(f"Некорректный формат даты: {date_str}")

date_str = "некорректная_дата"
day = get_day_of_week(date_str)
if day:
  print(f"Для даты {date_str} день недели: {day}")
else:
  print(f"Некорректный формат даты: {date_str}")