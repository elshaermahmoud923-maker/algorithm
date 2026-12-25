import heapq
import re
from collections import Counter


def top_k_frequent_words(text: str, k: int):
    words = re.findall(r"\b\w+\b", text.lower())
    freq_map = Counter(words)

    min_heap = []
    for word, count in freq_map.items():
        heapq.heappush(min_heap, (count, word))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return sorted(min_heap, key=lambda x: (-x[0], x[1]))


if name == "main":
    sample_text = """
    Divide and conquer is a great algorithm design paradigm.
    Merge sort uses divide and conquer. Quicksort also uses divide and conquer.
    Algorithm analysis helps us understand merge sort and quicksort.
    """
    k = 3
    top_words = top_k_frequent_words(sample_text, k)

    print(f"أكثر {k} كلمات تكراراً:")
    for count, word in top_words:
        print(f"- {word}: {count} مرات")