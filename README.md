# Калькулятор

Лабораторна робота № 3 з хмарних обчислень, варіант 1. Консольний застосунок на Python 3.12 додає та віднімає десяткові числа.

## Приклади запуску

```sh
python calculator.py add 0.1 0.2
python calculator.py subtract 5.5 2
```

Перша команда виводить `0.3`, друга — `3.5`.

## Тести й GitHub Actions

Локальний запуск тестів: `python -m unittest -v`.

Workflow `.github/workflows/ci-cd.yml` виконується для push або pull request. Спочатку запускається завдання `test`. Завдання `simulate-deploy` залежить від успіху `test` через `needs: test` і виводить `Deployed` у журнал. Якщо будь-який тест падає, симуляцію пропущено.
