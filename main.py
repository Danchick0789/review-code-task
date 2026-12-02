import datetime as dt


class Record:
    def __init__(self, amount, comment, date=''):
        self.amount = amount
        self.date = (
            # Используй .today() вместо .now().date() и далее по коду
            dt.datetime.now().date() if
            not
            date else dt.datetime.strptime(date, '%d.%m.%Y').date())
        self.comment = comment


class Calculator:
    def __init__(self, limit):
        self.limit = limit
        self.records = []

    def add_record(self, record):
        self.records.append(record)

    def get_today_stats(self):
        # Вынеси в переменную текущую дату, потому что вычисление в цикле одного итого же
        return sum([rec.amount for rec in self.records if rec.date == dt.datetime.now().date()])

    def get_week_stats(self):
        today = dt.datetime.now().date()
        return sum([rec.amount for rec in self.records if 7 > (today - rec.date).days >= 0])


class CaloriesCalculator(Calculator):
    def get_calories_remained(self):  # Получает остаток калорий на сегодня
        # Надо назвать переменную со смыслом, например remaining_calories
        x = self.limit - self.get_today_stats()
        if x > 0:
            # Для переноса используй не \, а скобки
            # В первой части нет подстановки переменных, поэтому префикс f ставить не надо
            return f'Сегодня можно съесть что-нибудь' \
                   f' ещё, но с общей калорийностью не более {x} кКал'
        else:
            return ('Хватит есть!')


class CashCalculator(Calculator):
    USD_RATE = float(60)  # Курс доллар США.
    EURO_RATE = float(70)  # Курс Евро.

    # переменные записываються строчными буквами usd_rate
    def get_today_cash_remained(self, currency,
                                USD_RATE=USD_RATE, EURO_RATE=EURO_RATE):
        cash_remained = self.limit - self.get_today_stats()

        # используй осмысленные названия переменных
        d = {'usd': (USD_RATE, 'USD'), 'eur': (EURO_RATE, 'Euro'), 'rub': (1.0, 'руб')}

        rate = d.get(currency)
        if rate is None:
            return f'Неизвестная валюта {currency}'

        cash_remained /= rate[0]
        # Используй rate, уже получал кортеж из словаря
        currency_type = d.get(currency)[1]

        if cash_remained > 0:
            return (
                f'На сегодня осталось {round(cash_remained, 2)} '
                f'{currency_type}'
            )
        # elif не нужен, достаточно if, потому что выше используется return
        elif cash_remained == 0:
            return 'Денег нет, держись'
        # Проверка избыточна
        elif cash_remained < 0:
            # строка снова через \
            # Рекомендуются f строки
            return 'Денег нет, держись:' \
                   ' твой долг - {0:.2f} {1}'.format(-cash_remained,
                                                     currency_type)
    # Можно удалить, строчки делают лишнюю работу, get_week_stats и так берётся из class Calculator
    def get_week_stats(self):
        super().get_week_stats()
