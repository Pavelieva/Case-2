def get_date():
  """
  Запрашивает у пользователя день, месяц и год рождения и возвращает кортеж.
  """
  while True:
    try:
      day = int(input("Введите день рождения: "))
      if 1 <= day <= 31:
        break
      else:
        print("Некорректный день. Введите число от 1 до 31.")
    except ValueError:
      print("Некорректный ввод. Введите число.")

  while True:
    try:
      month = int(input("Введите месяц рождения (число): "))
      if 1 <= month <= 12:
        break
      else:
        print("Некорректный месяц. Введите число от 1 до 12.")
    except ValueError:
      print("Некорректный ввод. Введите число.")
  
  while True:
    try:
      year = int(input("Введите год рождения: "))
      if year > 0: # Простая проверка на положительный год.  Можно добавить более строгую валидацию.
        break
      else:
        print("Некорректный год. Введите положительное число.")
    except ValueError:
      print("Некорректный ввод. Введите число.")
  
  return day, month, year

def main():
  """
  Основная функция программы.
  """
  birth_day, birth_month, birth_year = get_date()
  print(f"Дата рождения: {birth_day}.{birth_month}.{birth_year}")

if __name__ == "__main__":
  main()