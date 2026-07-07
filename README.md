# UI Tests — Saucedemo

Учебный проект UI-автотестов на Python + Playwright.

## Стек
- Python 3.14
- pytest
- playwright

## Что тестируется
Сайт: https://saucedemo.com

- Логин (успешный)
- Страница товаров (заголовок, количество)
- Добавление товара в корзину
- Логаут

## Как запустить

Установить зависимости:

pip install pytest-playwright

playwright install

Запустить тесты (с браузером):

pytest test_ui.py -v --headed

Запустить без браузера:

pytest test_ui.py -v