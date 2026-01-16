from collections import Counter
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Конфигурация
SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']
SPREADSHEET_ID = '1_WMDA8w6yvNRWxVHFeo-HuMyXibZjCfW8bsxRIBlr4o'
RANGE_NAME = 'Лист1!A:G'
CREDENTIALS_FILE = 'read-docs-484509-d27381900b75.json'


def connect_to_google_sheets():
    """Подключение к Google Sheets API"""
    try:
        creds = service_account.Credentials.from_service_account_file(
            CREDENTIALS_FILE, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)
        return service
    except Exception as e:
        print(f"Ошибка подключения к Google Sheets: {e}")
        return None


def get_sheet_data(service, spreadsheet_id, range_name):
    """Получение данных из Google Sheets"""
    try:
        sheet = service.spreadsheets()
        result = sheet.values().get(
            spreadsheetId=spreadsheet_id,
            range=range_name
        ).execute()

        values = result.get('values', [])

        if not values:
            print('Данные не найдены.')
            return []

        return values
    except Exception as e:
        print(f"Ошибка получения данных: {e}")
        return []


def analyze_data(data):
    """Анализ данных и подсчет заявок по категориям"""
    if not data:
        print("Нет данных для анализа")
        return {}

    category_index = 5  # Индекс столбца категории в таблице

    start_index = 1 if len(data) > 1 else 0

    categories = []
    for i in range(start_index, len(data)):
        if i < len(data) and category_index < len(data[i]):
            category = data[i][category_index].strip()
            if category:
                categories.append(category)

    category_counts = Counter(categories)

    return dict(category_counts)


def print_statistics(category_counts):
    """Вывод статистики в читаемом формате"""
    if not category_counts:
        print("Статистика не доступна")
        return

    print("=" * 50)
    print("СТАТИСТИКА ЗАЯВОК ПО КАТЕГОРИЯМ")
    print("=" * 50)

    total_applications = sum(category_counts.values())

    sorted_categories = sorted(category_counts.items(),
                             key=lambda x: x[1],
                             reverse=True)

    for category, count in sorted_categories:
        percentage = (count / total_applications) * 100 if total_applications > 0 else 0
        print(f"{category}: {count} заявок ({percentage:.1f}%)")

    print("=" * 50)
    print(f"Всего заявок: {total_applications}")
    print(f"Всего категорий: {len(category_counts)}")

    # Находим самую популярную категорию
    if sorted_categories:
        most_popular_category, most_popular_count = sorted_categories[0]
        print(f"Самая популярная категория: '{most_popular_category}' "
              f"({most_popular_count} заявок)")
    print("=" * 50)


def main():
    """Основная функция"""
    print("Подключение к Google Sheets...")

    # Подключаемся к Google Sheets
    service = connect_to_google_sheets()
    if not service:
        return

    # Получаем данные
    print("Загрузка данных из таблицы...")
    data = get_sheet_data(service, SPREADSHEET_ID, RANGE_NAME)

    if data:
        # Анализируем данные
        print("Анализ данных...")
        category_counts = analyze_data(data)

        # Выводим статистику
        print_statistics(category_counts)
    else:
        print("Не удалось получить данные из таблицы")


if __name__ == "__main__":
    main()
