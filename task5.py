from dataclasses import dataclass
import random


@dataclass
class Task:
    name: str
    priority: int
    arrival_time: int


class MaxHeapScheduler:
    def init(self):
        self.heap = []

    def insert(self, task: Task):
        self.heap.append(task)
        self._sift_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None
        top = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self._heapify(0)
        return top

    def increase_key(self, index: int, new_priority: int):
        if index < 0 or index >= len(self.heap):
            return
        if new_priority < self.heap[index].priority:
            return
        self.heap[index].priority = new_priority
        self._sift_up(index)

    def _sift_up(self, i: int):
        while i > 0:
            parent = (i - 1) // 2
            if self._higher_priority(self.heap[i], self.heap[parent]):
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def _heapify(self, i: int):
        n = len(self.heap)
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and self._higher_priority(self.heap[left], self.heap[largest]):
            largest = left
        if right < n and self._higher_priority(self.heap[right], self.heap[largest]):
            largest = right
        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self._heapify(largest)

    @staticmethod
    def _higher_priority(a: Task, b: Task):
        if a.priority != b.priority:
            return a.priority > b.priority
        return a.arrival_time < b.arrival_time

    def len(self):
        return len(self.heap)


def run_with_sorted_list(tasks):
    ordered = []
    for t in tasks:
        ordered.append(t)
        ordered.sort(key=lambda x: (-x.priority, x.arrival_time))
    result = []
    while ordered:
        result.append(ordered.pop(0))
    return result


def main():
    example_tasks = [
        Task("A", 3, 0),
        Task("B", 9, 1),
        Task("C", 5, 2),
        Task("D", 7, 3),
    ]
    scheduler = MaxHeapScheduler()
    for t in example_tasks:
        scheduler.insert(t)
    order = []
    while len(scheduler) > 0:
        task = scheduler.extract_max()
        order.append(task.name)
    print("Example run order:", order)

    rng = random.Random(42)
    random_tasks = [
        Task(f"T{i}", rng.randint(1, 20), i)
        for i in range(20)
    ]

    heap_scheduler = MaxHeapScheduler()
    for t in random_tasks:
        heap_scheduler.insert(t)
    heap_order = []
    while len(heap_scheduler) > 0:
        t = heap_scheduler.extract_max()
        heap_order.append((t.name, t.priority))

    list_order = [(t.name, t.priority) for t in run_with_sorted_list(random_tasks)]

    print("Matches sorted-list baseline:", heap_order == list_order)
    print("Random tasks run order:", heap_order)


if name == "main":
    main()