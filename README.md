# GoRest API Automated Tests

Проект с автоматизированными и ручными API-тестами для сервиса [GoRest](https://gorest.co.in) (`public/v2/users`).  
Включает проверку позитивных и негативных сценариев создания и получения пользователей с использованием фикстур, параметризации и очистки тестовых данных.

## Стек технологий
* **Язык:** Python 3.12+
* **Тестовый фреймворк:** Pytest
* **HTTP-клиент:** Requests
* **Управление окружением:** python-dotenv
* **Ручное тестирование:** Postman (коллекция запросов приложена в папке `/postman`)

## Покрытые тест-кейсы

### Позитивные сценарии
* `test_create_user_success` — успешное создание пользователя (`POST /users`, статус `201`), проверка полей ответа и последующее удаление тестовой записи (`DELETE`).
* `test_get_user_by_id` — получение данных созданного пользователя по ID (`GET /users/{id}`, статус `200`) с использованием фикстуры `created_user`.

### Негативные сценарии
* `test_create_user_without_token` — попытка создания пользователя без заголовка авторизации (ожидаемый статус `401 Unauthorized`).
* `test_create_user_duplicate_email` — попытка регистрации пользователя с уже существующим в системе email (ожидаемый статус `422 Unprocessable Entity`).
* `test_create_user_invalid_fields` — параметризованная проверка валидации обязательных полей (`name`, `email`, `gender`, `status`) при передаче некорректных значений (ожидаемый статус `422`).

## Структура проекта
```text
gorest-api-tests/
├── postman/              # Экспортированная коллекция запросов для Postman
├── conftest.py           # Фикстуры (авторизация, генерация данных, setup/teardown юзера)
├── test_users.py         # Набор API-тестов
├── .env.example          # Пример файла с переменными окружения
├── .gitignore            # Исключения для Git (.env, venv, кэш)
├── requirements.txt      # Зависимости проекта
└── README.md             # Документация проекта
```

## Инструкция по запуску

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone <https://github.com/Vittu225/gorest-api-tests>
   cd gorest-api-tests
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv venv
   # Для Windows:
   .\venv\Scripts\activate
   # Для Linux/macOS:
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Настройте переменные окружения:**
   Создайте файл `.env` на основе `.env.example` и укажите ваш личный токен с сайта GoRest:
   ```env
   GOREST_TOKEN=your_gorest_token_here
   ```

5. **Запустите тесты:**
   ```bash
   pytest -v
   ```
