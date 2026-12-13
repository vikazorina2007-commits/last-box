# Вариант 1. «Последняя коробка»

Сервис резервирования товаров для магазина настольных игр. Нужен Python 3.12.

## Установка и запуск

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m uvicorn app:app
```

Сервис откроется на http://127.0.0.1:8000, документация: http://127.0.0.1:8000/docs.
Начальные данные берутся из `examples/config.json`, другой файл можно указать в `APP_CONFIG`.

## Проверки

```bash
python -m pytest -q
ruff check .
```

## Демонстрационный сценарий

Команды для bash (на Windows: Git Bash). Выполнять по порядку после нового запуска сервера.

```bash
curl -i -X POST http://127.0.0.1:8000/reservations -H "Content-Type: application/json" -d '{"id":"r1","sku":"A","quantity":5}'
# 201 {"id":"r1"}

curl -i -X POST http://127.0.0.1:8000/reservations -H "Content-Type: application/json" -d '{"id":"r2","sku":"A","quantity":1}'
# 409 {"detail":"insufficient_stock"}

curl -i http://127.0.0.1:8000/state
# 200 {"available":{"A":0},"active_ids":["r1"]}

curl -i -X DELETE http://127.0.0.1:8000/reservations/r1
# 204, пустое тело

curl -i -X POST http://127.0.0.1:8000/reservations -H "Content-Type: application/json" -d '{"id":"r2","sku":"A","quantity":1}'
# 201 {"id":"r2"}

curl -i http://127.0.0.1:8000/state
# 200 {"available":{"A":4},"active_ids":["r2"]}
```

## GitHub Actions

- Запуск с ошибкой: https://github.com/vikazorina2007-commits/last-box/actions/runs/49157351209/job/151217872249?pr=1
- Запуск после исправления: https://github.com/vikazorina2007-commits/last-box/actions/runs/49157738692/job/151219119194?pr=1
