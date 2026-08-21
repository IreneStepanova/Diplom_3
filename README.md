# Stellar Burgers UI tests

UI-автотесты для [Stellar Burgers](https://stellarburgers.education-services.ru/), реализованные на Python, Selenium, pytest и Allure. Элементы и действия страниц описаны Page Object-классами в `pages/`.

## Запуск

Для запуска нужны Python 3.10+, Google Chrome и Mozilla Firefox. Драйверы браузеров загружает Selenium Manager.

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest
```

По умолчанию браузеры запускаются с интерфейсом. Для headless-режима:

```bash
HEADLESS=true python3 -m pytest
```

## Allure

Результаты формируются в `allure-results`. Открыть отчёт после тестов:

```bash
allure serve allure-results
```
