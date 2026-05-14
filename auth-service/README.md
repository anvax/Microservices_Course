# Auth Service - Сервис аутентификации

## Задачи сервиса
- Регистрация новых пользователей
- Аутентификация и выдача JWT токенов
- Управление ролями (pilot, engineer, admin)
- Просмотр профиля пользователя

## Логика работы
1. Пользователь регистрируется с email и паролем
2. Пароль хэшируется с помощью bcrypt
3. При логине генерируется JWT токен с user_id, email, role
4. Токен возвращается клиенту для дальнейших запросов

## API Endpoints
- POST /auth/register - регистрация
- POST /auth/login - вход
- GET /auth/me - информация о текущем пользователе
- GET /auth/users - список пользователей (admin)
- PATCH /auth/users/{id}/role - смена роли (admin)

## Запуск
```bash
cd auth-service
pip install -r requirements.txt
python -m app.main
# или через docker-compose из корня проекта