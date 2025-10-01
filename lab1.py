import csv
from datetime import datetime, timedelta

import requests


def get_inr_rate(date_str):
    """
    Получает курс индийской рупии (INR) на указанную дату.
    :param date_str: дата в формате 'YYYY/MM/DD'
    :return: курс INR (float) или None, если данных нет
    """
    url = f"https://www.cbr-xml-daily.ru/archive/{date_str}/daily_json.js"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data['Valute']['INR']['Value']  # ← Ключевой момент: INR вместо USD
        else:
            print(f"  {date_str}: статус {response.status_code}")
            return None
    except Exception as e:
        print(f" {date_str}: ошибка {e}")
        return None

def generate_date_range(start_date, end_date):
    """
    Генерирует список дат от start_date до end_date.
    """
    dates = []
    current_date = start_date
    while current_date <= end_date:
        dates.append(current_date.strftime("%Y/%m/%d"))
        current_date += timedelta(days=1)
    return dates

def main():
    print("Начинаем сбор данных по курсу индийской рупии (INR)...")
    end_date = datetime.today()
    start_date = datetime(2016, 1, 1)  # ← Данные доступны с ~2016 года

    dates = generate_date_range(start_date, end_date)
    data = []

    for date_str in dates:
        rate = get_inr_rate(date_str)
        if rate is not None:
            formatted_date = date_str.replace('/', '-')
            data.append([formatted_date, rate])
            print(f" {formatted_date}: {rate} RUB")
        else:
            print(f"--- {date_str}: данные не найдены")

    with open('dataset.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Date', 'INR_Rate'])  # ← Изменили заголовок
        writer.writerows(data)

    print(f"\n Успешно сохранено {len(data)} записей в dataset.csv")

if __name__ == "__main__":
    main()