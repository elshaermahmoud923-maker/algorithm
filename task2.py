import random
import sys
import time
import matplotlib.pyplot as plt

sys.setrecursionlimit(200000)


def insertion_sort(a):
    arr = a.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)


def merge(L, R):
    out, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            out.append(L[i])
            i += 1
        else:
            out.append(R[j])
            j += 1
    return out + L[i:] + R[j:]


def quicksort(a, p, r):
    if p < r:
        q = partition(a, p, r)
        quicksort(a, p, q - 1)
        quicksort(a, q + 1, r)


def partition(a, p, r):
    x = a[r]
    i = p - 1
    for j in range(p, r):
        if a[j] <= x:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[r] = a[r], a[i + 1]
    return i + 1


def run_quicksort(a):
    arr = a.copy()
    if len(arr) > 1:
        quicksort(arr, 0, len(arr) - 1)
    return arr


def measure_time(func, data):
    start = time.perf_counter()
    func(data)
    end = time.perf_counter()
    return end - start


def main():
    sizes = [1000, 2000, 5000, 10000, 20000, 50000, 100000]
    quadratic_limit = 10000

    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quicksort": run_quicksort,
        "Python sorted()": sorted,
    }

    data_types = ["random", "sorted", "reversed"]
    results = {dt: {alg: [] for alg in algorithms} for dt in data_types}

    for n in sizes:
        random_data = [random.randint(0, 100000) for _ in range(n)]
        sorted_data = list(range(n))
        reversed_data = list(range(n, 0, -1))

        datasets = {
            "random": random_data,
            "sorted": sorted_data,
            "reversed": reversed_data,
        }

        print(f"n = {n}")
        for dt, data in datasets.items():
            for name, func in algorithms.items():
                if name == "Insertion Sort" and dt in ("random", "reversed") and n > quadratic_limit:
                    results[dt][name].append(None)
                    continue
                if name == "Quicksort" and dt in ("sorted", "reversed") and n > quadratic_limit:
                    results[dt][name].append(None)
                    continue

                t = measure_time(func, data)
                results[dt][name].append(t)
                print(f"  {dt} | {name}: {t:.6f} s")

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    for idx, dt in enumerate(data_types):
        ax = axes[idx]
        for name in algorithms:
            xs = [n for n, t in zip(sizes, results[dt][name]) if t is not None]
            ys = [t for t in results[dt][name] if t is not None]
            ax.plot(xs, ys, marker="o", label=name)
        ax.set_title(f"{dt.capitalize()} Data")
        ax.set_xlabel("Input Size (n)")
        ax.set_ylabel("Time (seconds)")
        ax.legend()
        ax.grid(True)

    plt.tight_layout()
    plt.savefig("sorting_benchmark.png")
    plt.show()


if name == "main":
    main()