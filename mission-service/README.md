# Mission Service - Управление миссиями дронов

## Задачи сервиса
- Создание и управление полётными миссиями
- Назначение дронов на миссии
- Генерация отчётов об инспекции
- Валидация JWT токенов
- Управление виртуальными дронами

## Логика работы
1. Пользователь отправляет JWT в заголовке Authorization
2. Сервис валидирует токен локально (без вызова auth-service)
3. Из токена извлекаются user_id, email, role
4. Проверяются права доступа для разных операций
5. Миссии управляются через REST API

## API Endpoints
- GET /missions - список миссий
- POST /missions - создать миссию
- GET /missions/{id} - детали миссии
- POST /missions/{id}/start - запустить миссию
- POST /missions/{id}/complete - завершить миссию
- POST /missions/{id}/cancel - отменить миссию
- GET /drones - список дронов

## Запуск
```bash
cd mission-service
pip install -r requirements.txt
python -m app.main