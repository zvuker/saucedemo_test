# saucedemo tests

Автоматизированные тесты авторизации на сайте https://www.saucedemo.com/ с использованием Python, Selenium, Page Object и Allure.

## Требования

- Docker 
- Или Python 3.10 + виртуальное окружение (для локального запуска)

## Установка и запуск


# сборка образа
docker build -t effective_mobile .

# Запуск тестов
docker run --rm effective_mobile

# отчеты
allure serve reports/allure-results