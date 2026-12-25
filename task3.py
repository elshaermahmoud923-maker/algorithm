import heapq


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
        if L[i][0] <= R[j][0]:
            out.append(L[i])
            i += 1
        else:
            out.append(R[j])
            j += 1
    return out + L[i:] + R[j:]


def min_meeting_rooms(meetings):
    if not meetings:
        return 0

    sorted_meetings = merge_sort(meetings)
    min_heap = []

    for start, end in sorted_meetings:
        if min_heap and min_heap[0] <= start:
            heapq.heappop(min_heap)
        heapq.heappush(min_heap, end)

    return len(min_heap)


if name == "main":
    meetings = [(0, 30), (5, 10), (15, 20)]
    rooms = min_meeting_rooms(meetings)
    print(f"Minimum number of rooms required: {rooms}")