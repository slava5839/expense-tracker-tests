# Автотесты для проекта «Трекер личных расходов»

Отдельный проект для независимого запуска unit- и интеграционных тестов приложения `expense-tracker-lab2` через консоль.

## Структура
- `tests/test_unit_transactions.py` — unit-тесты валидации, фильтрации, баланса и хеширования паролей.
- `tests/test_unit_budgets.py` — unit-тесты логики бюджетов (пороги 80% и 100%).
- `tests/test_unit_analytics.py` — unit-тесты долей категорий, сравнения месяцев и экспорта CSV.
- `tests/test_integration_db.py` — интеграционные тесты регистрации, авторизации и SQLite на изолированной БД `test_budget.db`.

## Запуск тестов

Положите папку `expense-tracker-tests` рядом с папкой `expense-tracker-lab2` (в одной общей папке) и выполните из `expense-tracker-tests`:

```bash
pip install -r requirements.txt
pytest -v
```

Если папка с приложением лежит в другом месте, укажите путь к ней через переменную окружения `EXPENSE_TRACKER_PATH`.
