from .errors import EmptyStructureError, InvalidInputTypeError


class PriorityQueue:
    """Очередь с приоритетами"""

    def __init__(self):
        self._heap = []
        self._seq = 0

    def push(self, item, priority=None):
        """Добавляет элемент в очередь(меньший приоритет извлекается раньше)"""
        prio = item if priority is None else priority
        entry = (prio, self._seq, item)
        self._seq += 1
        self._heap.append(entry)
        try:
            self._sift_up(len(self._heap) - 1)
        except TypeError as exc:
            self._heap.pop()
            raise InvalidInputTypeError("приоритеты нельзя сравнить между собой") from exc

    def pop(self):
        """Удаляет и возвращает элемент с наименьшим приоритетом"""
        if not self._heap:
            raise EmptyStructureError("очередь с приоритетами пуста")
        top = self._heap[0][2]
        last = self._heap.pop()
        if self._heap:
            self._heap[0] = last
            self._sift_down(0)
        return top

    def peek(self):
        """Возвращает элемент с наименьшим приоритетом без удаления"""
        if not self._heap:
            raise EmptyStructureError("очередь с приоритетами пуста")
        return self._heap[0][2]

    def __len__(self):
        return len(self._heap)

    def __bool__(self):
        return bool(self._heap)

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self._heap[idx] < self._heap[parent]:
                self._heap[idx], self._heap[parent] = self._heap[parent], self._heap[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx):
        size = len(self._heap)
        while True:
            left = 2 * idx + 1
            if left >= size:
                break
            smallest = left
            right = left + 1
            if right < size and self._heap[right] < self._heap[smallest]:
                smallest = right
            if self._heap[idx] <= self._heap[smallest]:
                break
            self._heap[idx], self._heap[smallest] = self._heap[smallest], self._heap[idx]
            idx = smallest
