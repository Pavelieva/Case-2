def is_leap_year(year):
  """
  Определяет, является ли год високосным.

  Args:
    year: Целое число, представляющее год.

  Returns:
    True, если год високосный, False в противном случае.
  """
  if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    return True
  else:
    return False

# Пример использования:
year = 2024
if is_leap_year(year):
  print(f"{year} - високосный год")
else:
  print(f"{year} - не високосный год")