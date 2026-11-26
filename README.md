# Консольный калькулятор

Практическая работа № 4. Арина.

```sh
docker compose build
docker compose run --rm calculator
docker compose run --rm calculator --history
```

Введите два числа и выберите одну из четырёх арифметических операций. Калькулятор сохраняет успешные вычисления в `/data/history.sqlite3`. Каталог `/data` подключён к именованному тому `arina-calculator-history`, поэтому следующему контейнеру доступна история предыдущего запуска.
