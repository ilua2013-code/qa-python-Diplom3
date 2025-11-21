Отчет по автоматизированному тестированию - QA Python Diplom 3
Описание проекта
Проект автоматизированного тестирования веб-приложения с использованием Python, Selenium и Pytest.

Установка и настройка
1. Клонирование репозитория и настройка окружения
bash
git clone <url-репозитория>
cd qa-python-Diplom3
2. Создание виртуального окружения
bash
python -m venv venv

# Активация для Linux/Mac
source venv/bin/activate

# Активация для Windows
venv\Scripts\activate
3. Установка зависимостей
bash
pip install -r requirements.txt
Запуск тестов
Запуск в браузере Chrome
bash
pytest --browser=chrome tests/
Запуск в браузере Firefox
bash
pytest --browser=firefox tests/
Запуск с генерацией Allure отчетов
bash
# Запуск тестов с сохранением результатов
pytest --browser=chrome tests/ --alluredir=allure-results

# Генерация и просмотр отчета
allure serve allure-results
Запуск конкретных категорий тестов
bash
# Запуск только тестов заказов
pytest --browser=chrome tests/test_order.py

# Запуск тестов с определенной маркировкой
pytest --browser=chrome -m "smoke" tests/
Структура проекта
tests/ - файлы с тестами

pages/ - классы Page Object Model

locators/ - локаторы элементов

allure-results/ - результаты выполнения тестов

reports/ - сгенерированные отчеты

Поддерживаемые браузеры
✅ Google Chrome

✅ Mozilla Firefox

Требования
Python 3.8+

Selenium WebDriver

Pytest

Allure-pytest

ChromeDriver/GeckoDriver

Конфигурация
Браузер для запуска тестов выбирается через параметр командной строки:
--browser=chrome|firefox

Особенности реализации
Page Object Model
Проект использует паттерн Page Object Model для организации кода тестов:

Каждая страница представлена отдельным классом

Локаторы вынесены в отдельные файлы

Бизнес-логика отделена от реализации поиска элементов

Система отчетности
Интеграция с Allure для детализированных отчетов

Скриншоты при падении тестов

Логирование шагов выполнения

Параметризация тестов
Поддержка запуска в разных браузерах

Гибкая настройка через командную строку

Возможность маркировки тестов для selective running

Проект обеспечивает надежное и масштабируемое решение для автоматизированного тестирования веб-приложения с полным циклом от написания тестов до генерации подробных отчетов.