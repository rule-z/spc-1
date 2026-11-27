from datetime import date
import calendar

def ask_int(message, lo, hi):
    """Запрашивает целое число в диапазоне [lo, hi]."""
    while True:
        raw = input(message)
        try:
            n = int(raw)
        except ValueError:
            print(f"  Ошибка: введите целое число от {lo} до {hi}")
            continue
        if lo <= n <= hi:
            return n
        print(f"  Ошибка: число должно быть от {lo} до {hi}")

def get_day_of_week(d):
    """Определяет день недели для заданной даты."""
    days = ["Понедельник", "Вторник", "Среда", "Четверг",
            "Пятница", "Суббота", "Воскресенье"]
    return days[d.weekday()]

def is_leap_year(year):
    """Проверяет, является ли год високосным."""
    return calendar.isleap(year)

def get_age(birth):
    """Вычисляет текущий возраст пользователя."""
    today = date.today()
    age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    return age

def get_age_word(age):
    """Склонение слова «год» по числу."""
    last_digit = age % 10
    last_two = age % 100
    if 11 <= last_two <= 14:
        return "лет"
    if last_digit == 1:
        return "год"
    if 2 <= last_digit <= 4:
        return "года"
    return "лет"

DIGIT_PATTERNS = {
    '0': [' *** ', '*   *', '*   *', '*   *', ' *** '],
    '1': ['  *  ', ' **  ', '  *  ', '  *  ', ' *** '],
    '2': [' *** ', '*   *', '   * ', '  *  ', '*****'],
    '3': [' *** ', '*   *', '  ** ', '*   *', ' *** '],
    '4': ['*   *', '*   *', '*****', '    *', '    *'],
    '5': ['*****', '*    ', ' *** ', '    *', '*****'],
    '6': [' *** ', '*    ', '**** ', '*   *', ' *** '],
    '7': ['*****', '   * ', '  *  ', ' *   ', '*    '],
    '8': [' *** ', '*   *', ' *** ', '*   *', ' *** '],
    '9': [' *** ', '*   *', ' ****', '    *', ' *** '],
    ' ': ['     ', '     ', '     ', '     ', '     '],
}

def print_date(d):
    date_str = f"{d.day:02d} {d.month:02d} {d.year}"
    lines = ['', '', '', '', '']

    for ch in date_str:
        pattern = DIGIT_PATTERNS.get(ch, DIGIT_PATTERNS[' '])
        for i in range(5):
            lines[i] += pattern[i] + '  '

    print('\nДата рождения:')
    for line in lines:
        print(line)

def main():
    current_year = date.today().year

    day = ask_int('Введите день рождения (1-31): ', 1, 31)
    month = ask_int('Введите месяц рождения (1-12): ', 1, 12)
    year = ask_int(f'Введите год рождения (1900-{current_year}): ', 1900, current_year)

    # Проверка существования даты (например, 31 февраля)
    try:
        birth = date(year, month, day)
    except ValueError:
        print('Ошибка: такой даты не существует!')
        return

    if birth > date.today():
        print('Ошибка: дата рождения в будущем!')
        return
         
    age = get_age(birth)
    day_of_week = get_day_of_week(birth)
    leap = is_leap_year(birth.year)

    print_date(birth)
    print(f'День недели: {day_of_week}')
    print(f'Год {birth.year} {"является" if leap else "не является"} високосным')
    print(f'Ваш возраст: {age} {get_age_word(age)}')

if __name__ == '__main__':
    main()