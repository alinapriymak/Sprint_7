# API тестирование сервиса Яндекс Самокат

## Описание проекта
Проект содержит автоматизированные тесты для API учебного сервиса [Яндекс Самокат](https://qa-scooter.praktikum-services.ru/).

## Документация API
[Документация API](https://qa-scooter.praktikum-services.ru/docs/)


## Структура проекта
```
Sprint_7/
├── api.py # Функции для работы с API
├── conftest.py # Фикстуры для очистки данных
├── requirements.txt # Зависимости проекта
├── README.md # Документация
├── utils/
│ ├── helpers.py # Вспомогательные функции
│ └── urls.py # Базовый URL
├── tests/
│ ├── test_create_courier.py # Тесты создания курьера
│ ├── test_login_courier.py # Тесты логина курьера
│ ├── test_orders.py # Тесты создания заказа
│ └── test_orders_list.py # Тесты получения списка заказов
├── allure-results/ 
└── allure-report/ # Сгенерированный Allure-отчёт
```


## Установка и запуск

### 1. Клонирование репозитория
```bash
git clone <url-репозитория>
cd Sprint_7
```


### 2. Установка зависимостей

```
pip install -r requirements.txt
```


### 3. Запуск всех тестов

```
pytest tests/ -v
```

### 4. Запуск конкретного тестового файла

```
pytest tests/test_create_courier.py -v
pytest tests/test_login_courier.py -v
pytest tests/test_orders.py -v
pytest tests/test_orders_list.py -v
```

### 5. Allure-отчёт

#### Запуск тестов с сохранением результатов
```
pytest tests/ --alluredir=allure-results
```

##### Генерация HTML-отчёта
```
allure generate allure-results -o allure-report --clean
```

##### Открытие отчёта в браузере
```
allure open allure-report
```

## Описание тестов

**1. Создание курьера (test_create_courier.py)**
- Успешное создание курьера
- Нельзя создать двух одинаковых курьеров
- Создание курьера без обязательных полей (логин/пароль)

**2. Логин курьера (test_login_courier.py)**
- Успешный логин курьера
- Логин с неверными данными (логин/пароль)
- Логин без обязательных полей

**3. Создание заказа (test_orders.py)**
- Параметризованный тест с разными вариантами цвета самоката и без выбора цвета 
- Создание заказа без обязательных полей 

**4. Список заказов (test_orders_list.py)**
- Получение списка заказов возвращает список
- Обработка пустого списка заказов

## Очистка тестовых данных
Для курьеров: фикстура cleanup_courier удаляет созданных курьеров после тестов

Для заказов: фикстура cleanup_order отменяет созданные заказы после тестов




# Sprint_7
