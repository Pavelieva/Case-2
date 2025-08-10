from datetime import date

def calculate_age(birthdate):
    """
    Вычисляет возраст пользователя на основе его даты рождения.

    Аргументы:
        birthdate (str): Дата рождения в формате 'YYYY-MM-DD'.

    Возвращает:
        int: Возраст пользователя.
    """
    today = date.today()
    birth_year, birth_month, birth_day = map(int, birthdate.split('-'))
    age = today.year - birth_year - ((today.month, today.day) < (birth_month, birth_day))
    return age

# Пример использования
birthdate_input = input("Введите дату вашего рождения в формате YYYY-MM-DD: ")
try:
    age = calculate_age(birthdate_input)
    print(f"Ваш возраст: {age}")
except ValueError:
    print("Неверный формат даты. Пожалуйста, используйте YYYY-MM-DD.")