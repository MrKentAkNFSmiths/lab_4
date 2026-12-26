# Алгоритмический мини-пакет (algokit)
___
Устанавливаемый пакет с быстрой степенью, сортировкой выбором, пирамидальной сортировкой, очередью с приоритетами, генераторами наборов и benchmark.
___
## Что реализовано

>- Быстрая степень: `fast_pow_iter` (итеративно) и `fast_pow_rec` (рекурсивно) с проверкой типа (`InvalidInputTypeError`) и отрицательной степени (`InvalidInputValueError`).
>- Сортировки: `selection_sort` и `heap_sort` без `list.sort` и `sorted` (возвращают новый список, не изменяют входной, работают с пустым списком, дубликатами и отрицательными числами, при неверном типе вызывают `InvalidInputTypeError`).
>- Очередь с приоритетами: `PriorityQueue` (`push`, `pop`, `peek`, `len`, `bool`), при пустой очереди вызывает `EmptyStructureError`.
>- Генераторы наборов с `seed`: `random`, `sorted`, `reversed`, `nearly_sorted`, `duplicates`.
>- Benchmark: 5 повторов на независимых копиях входа (вне замера времени), сохраняет Markdown-таблицу.

## Установка

```bash
python3 -m venv venv
source venv/bin/activate
pip3 install -e ".[dev]"
```

## Запуск и проверка

```bash
python -m pytest
ruff check .
python -m algokit
```

При запуске `python -m algokit` программа выводит примеры работы алгоритмов и очереди с приоритетами, прогоняет benchmark на размерах `100`, `1000`, `10000` (по 5 повторов) и сохраняет таблицу в [benchmark.md](benchmark.md).

## Сложность и ограничение рекурсии

| Алгоритм / Операция | Лучшее время | Среднее время | Худшее время | Доп. память |
|---|---|---|---|---|
| `fast_pow_iter` | O(log n) | O(log n) | O(log n) | O(1) |
| `fast_pow_rec` | O(log n) | O(log n) | O(log n) | O(log n) |
| `selection_sort` | O(n^2) | O(n^2) | O(n^2) | O(n) (новый список) |
| `heap_sort` | O(n log n) | O(n log n) | O(n log n) | O(n) (новый список) |
| `PriorityQueue.push` | O(1) | O(log n) | O(log n) | O(1) |
| `PriorityQueue.pop` | O(log n) | O(log n) | O(log n) | O(1) |
| `PriorityQueue.peek` / `len` / `bool` | O(1) | O(1) | O(1) | O(1) |

В Python глубина рекурсии ограничена (`sys.getrecursionlimit()`, по умолчанию 1000 вызовов), при превышении возникает `RecursionError`. В `fast_pow_rec` степень на каждом шаге делится на 2, поэтому глубина вызовов равна примерно `log2(exp) + 1`, и стек не переполняется даже на очень больших степенях.

## Результаты benchmark

Полная таблица замеров сохранена в [benchmark.md](benchmark.md). Ниже краткое сравнение на случайном массиве (`random`):

| Размер | `selection_sort` (среднее, мс) | `heap_sort` (среднее, мс) |
|---:|---:|---:|
| 100 | 0.071 | 0.043 |
| 1000 | 7.249 | 0.723 |
| 10000 | 754.625 | 10.349 |

При увеличении массива в 10 раз время `selection_sort` растёт примерно в 100 раз (квадратичная сложность O(n^2)), а время `heap_sort` — примерно в 15 раз (сложность O(n log n)).

## Структура
```
Lab_4/
├── src/algokit/
│   ├── __init__.py
│   ├── __main__.py     # Вывод примеров и запуск benchmark
│   ├── benchmark.py    # Замеры и Markdown-таблица
│   ├── errors.py       # Кастомные исключения
│   ├── generators.py   # Генераторы наборов
│   ├── recursion.py    # Быстрая степень
│   ├── sorting.py      # selection_sort, heap_sort
│   └── structures.py   # PriorityQueue
├── tests/
│   └── test_algokit.py
├── benchmark.md
├── pyproject.toml
└── README.md
```
