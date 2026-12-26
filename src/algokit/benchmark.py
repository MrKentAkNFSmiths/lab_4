import time
from pathlib import Path

from .errors import InvalidInputValueError
from .generators import DATASETS
from .sorting import heap_sort, selection_sort

ALGORITHMS = {"selection_sort": selection_sort, "heap_sort": heap_sort}


def run_benchmark(sizes=(100, 1000, 10000), repeats=5, seed=42):
    """Замеряет время сортировок на независимых копиях входов"""
    if isinstance(repeats, bool) or not isinstance(repeats, int) or repeats < 1:
        raise InvalidInputValueError("число повторов должно быть >= 1")

    results = []
    for size in sizes:
        for dataset_name, gen in DATASETS.items():
            base_data = gen(size, seed=seed)
            for algo_name, sort_fn in ALGORITHMS.items():
                copies = [base_data.copy() for _ in range(repeats)]
                times = []
                for data in copies:
                    t0 = time.perf_counter()
                    sort_fn(data)
                    times.append((time.perf_counter() - t0) * 1000)

                results.append(
                    {
                        "algorithm": algo_name,
                        "dataset": dataset_name,
                        "size": size,
                        "repeats": repeats,
                        "min_ms": min(times),
                        "avg_ms": sum(times) / len(times),
                        "max_ms": max(times),
                    }
                )
    return results


def format_markdown_table(results):
    """Возвращает результаты benchmark в виде Markdown-таблицы"""
    lines = [
        "| Алгоритм | Набор | Размер | Повторы | Мин (мс) | Среднее (мс) | Макс (мс) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        lines.append(
            f"| {r['algorithm']} | {r['dataset']} | {r['size']} | {r['repeats']} "
            f"| {r['min_ms']:.3f} | {r['avg_ms']:.3f} | {r['max_ms']:.3f} |"
        )
    return "\n".join(lines) + "\n"


def save_report(results, path="benchmark.md"):
    Path(path).write_text(format_markdown_table(results), encoding="utf-8")
