import random

import pytest

from algokit import __main__ as app_main
from algokit.benchmark import format_markdown_table, run_benchmark, save_report
from algokit.errors import (
    EmptyStructureError,
    InvalidInputTypeError,
    InvalidInputValueError,
)
from algokit.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algokit.recursion import fast_pow_iter, fast_pow_rec
from algokit.sorting import heap_sort, selection_sort
from algokit.structures import PriorityQueue

SORTS = (selection_sort, heap_sort)


def test_fast_pow():
    cases = [(2, 0, 1), (0, 5, 0), (2, 10, 1024), (-2, 3, -8), (1.5, 2, 2.25)]
    for fn in (fast_pow_iter, fast_pow_rec):
        for base, exp, expected in cases:
            assert fn(base, exp) == expected


def test_fast_pow_errors():
    for fn in (fast_pow_iter, fast_pow_rec):
        with pytest.raises(InvalidInputValueError):
            fn(2, -1)
        with pytest.raises(InvalidInputTypeError):
            fn("2", 3)
        with pytest.raises(InvalidInputTypeError):
            fn(2, 1.5)
        with pytest.raises(InvalidInputTypeError):
            fn(2, True)


def test_sort_basic_cases():
    cases = [
        [],
        [42],
        [1, 2, 3],
        [3, 2, 1],
        [3, 1, 2, 1, 3],
        [-5, 10, 0, -5],
        generate_random(100, seed=7),
    ]
    for sort_fn in SORTS:
        for data in cases:
            assert sort_fn(data) == sorted(data)


def test_sort_keeps_original_list():
    for sort_fn in SORTS:
        original = [5, -2, 8, 1]
        result = sort_fn(original)
        assert result == [-2, 1, 5, 8]
        assert original == [5, -2, 8, 1]


def test_sort_errors():
    for sort_fn in SORTS:
        with pytest.raises(InvalidInputTypeError):
            sort_fn(123)
        with pytest.raises(InvalidInputTypeError):
            sort_fn([1, "a"])


def test_priority_queue():
    pq = PriorityQueue()
    assert len(pq) == 0
    assert not pq

    pq.push("средняя", priority=5)
    pq.push("срочная", priority=1)
    pq.push("вторая", priority=1)

    assert len(pq) == 3
    assert bool(pq) is True
    assert pq.peek() == "срочная"
    assert [pq.pop(), pq.pop(), pq.pop()] == ["срочная", "вторая", "средняя"]
    assert not pq


def test_priority_queue_errors():
    pq = PriorityQueue()
    with pytest.raises(EmptyStructureError):
        pq.pop()
    with pytest.raises(EmptyStructureError):
        pq.peek()

    pq.push(10)
    with pytest.raises(InvalidInputTypeError):
        pq.push("нельзя_сравнить")
    assert len(pq) == 1


def test_priority_queue_heap_invariant():
    """Инвариант min-кучи: родитель всегда не больше потомков."""
    pq = PriorityQueue()
    for val in generate_random(30, seed=99):
        pq.push(val)
        for i in range(1, len(pq._heap)):
            assert pq._heap[(i - 1) // 2] <= pq._heap[i]

    extracted = []
    while pq:
        extracted.append(pq.pop())
        for i in range(1, len(pq._heap)):
            assert pq._heap[(i - 1) // 2] <= pq._heap[i]
    assert extracted == sorted(extracted)


def test_generators_seed():
    for gen in (generate_random, generate_nearly_sorted, generate_duplicates):
        assert gen(30, seed=42) == gen(30, seed=42)
        assert gen(30, seed=42) != gen(30, seed=43)

    random.seed(1)
    first = generate_random(20, seed=10)
    random.seed(999)
    second = generate_random(20, seed=10)
    assert first == second


def test_generators_values_and_errors():
    assert generate_sorted(4) == [0, 1, 2, 3]
    assert generate_reversed(4) == [3, 2, 1, 0]
    assert len(set(generate_duplicates(50, seed=1, unique_count=3))) <= 3

    with pytest.raises(InvalidInputTypeError):
        generate_random("10")
    with pytest.raises(InvalidInputValueError):
        generate_random(-5)


def test_benchmark_report(tmp_path):
    results = run_benchmark(sizes=(20, 40), repeats=5, seed=12)
    assert len(results) == 20

    md = format_markdown_table(results)
    assert "| Алгоритм | Набор |" in md

    report_path = tmp_path / "report.md"
    save_report(results, report_path)
    assert report_path.read_text(encoding="utf-8") == md


def test_main_output(tmp_path, monkeypatch, capsys):
    report_path = tmp_path / "benchmark.md"
    monkeypatch.setattr(app_main, "run_benchmark", lambda: run_benchmark(sizes=(10,), repeats=5, seed=1))
    monkeypatch.setattr(app_main, "save_report", lambda res, path="benchmark.md": save_report(res, report_path))

    app_main.main()
    out = capsys.readouterr().out
    assert "Быстрая степень" in out
    assert "selection_sort:" in out
    assert "Очередь с приоритетами" in out
    assert "Benchmark" in out
    assert report_path.exists()
