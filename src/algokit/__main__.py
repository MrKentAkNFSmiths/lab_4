from .benchmark import format_markdown_table, run_benchmark, save_report
from .recursion import fast_pow_iter, fast_pow_rec
from .sorting import heap_sort, selection_sort
from .structures import PriorityQueue


def show():
    data = [5, -2, 8, 1, 5, 0]

    print("Быстрая степень")
    print("Итеративно:", fast_pow_iter(2, 10))
    print("Рекурсивно:", fast_pow_rec(2, 10))

    print("\nСортировки")
    print("Исходный список:", data)
    print("selection_sort:", selection_sort(data))
    print("heap_sort:", heap_sort(data))

    print("\nОчередь с приоритетами")
    pq = PriorityQueue()
    pq.push("средняя", priority=5)
    pq.push("срочная", priority=1)
    pq.push("низкая", priority=10)
    print("Следующий элемент:", pq.peek())
    print("Извлечение по приоритету:", *[pq.pop(), pq.pop(), pq.pop()])


def main():
    show()
    print("\nBenchmark")
    results = run_benchmark()
    print(format_markdown_table(results), end="")
    save_report(results, "benchmark.md")


if __name__ == "__main__":
    main()
