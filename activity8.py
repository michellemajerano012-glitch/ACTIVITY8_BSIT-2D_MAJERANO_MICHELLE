
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def peek(self):
        if len(self.heap) == 0:
            return None
        return self.heap[0]

    def extract(self):
        if len(self.heap) == 0:
            return None

        result = self.heap[0]
        last = self.heap.pop()

        if len(self.heap) > 0:
            self.heap[0] = last
            self.heapify(0)

        return result

    def heapify(self, i):
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left

        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify(smallest)

    def size(self):
        return len(self.heap)


class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i] > self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def extract(self):
        if len(self.heap) == 0:
            return None

        result = self.heap[0]
        last = self.heap.pop()

        if len(self.heap) > 0:
            self.heap[0] = last
            self.heapify(0)

        return result

    def heapify(self, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(self.heap) and self.heap[left] > self.heap[largest]:
            largest = left

        if right < len(self.heap) and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self.heapify(largest)


def heap_sort(arr):
    max_heap = MaxHeap()

    for value in arr:
        max_heap.insert(value)

    result = []

    while len(max_heap.heap) > 0:
        result.insert(0, max_heap.extract())

    return result


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None

    min_heap = MinHeap()

    for number in numbers:
        min_heap.insert(number)

        if min_heap.size() > k:
            min_heap.extract()

    return min_heap.peek()


def merge_k_sorted(arrays):
    min_heap = MinHeap()

    result = []

    for i in range(len(arrays)):
        if len(arrays[i]) > 0:
            min_heap.insert((arrays[i][0], i, 0))

    while min_heap.size() > 0:
        value, array_index, element_index = min_heap.extract()
        result.append(value)

        next_index = element_index + 1

        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]
            min_heap.insert((next_value, array_index, next_index))

    return result


def priority_scheduler(jobs):
    max_heap = MaxHeap()

    for priority, job in jobs:
        max_heap.insert((priority, job))

    release_order = []

    while len(max_heap.heap) > 0:
        release_order.append(max_heap.extract())

    return release_order


print("ACTIVITY 1: MIN-HEAP")

numbers = [5, 9, 11, 14, 19, 17, 18, 13]
min_heap = MinHeap()

for number in numbers:
    min_heap.insert(number)

print("Peek:", min_heap.peek())
print("Size:", min_heap.size())

print("Extract:")
while min_heap.size() > 0:
    print(min_heap.extract(), end=" ")

print("\n")


print("ACTIVITY 2: MAX-HEAP")

max_heap = MaxHeap()

for number in numbers:
    max_heap.insert(number)

print("Extract:")
while len(max_heap.heap) > 0:
    print(max_heap.extract(), end=" ")

print("\n")


print("ACTIVITY 3: HEAP SORT")

print(heap_sort([4, 10, 3, 5, 1]))
print(heap_sort([1, 2, 3, 4, 5]))
print(heap_sort([5, 4, 3, 2, 1]))
print(heap_sort([4, 2, 4, 1, 2]))
print(heap_sort([]))


print("\nACTIVITY 4: KTH LARGEST")

values = [7, 10, 4, 3, 20, 15]
k = 3

print("Kth largest:", kth_largest(values, k))


print("\nACTIVITY 5: MERGE K SORTED ARRAYS")

arrays = [
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]

print("Merged array:", merge_k_sorted(arrays))


print("\nACTIVITY 6: PRIORITY SCHEDULER")

jobs = [
    (2, "Job A"),
    (5, "Job B"),
    (1, "Job C"),
    (4, "Job D"),
    (3, "Job E")
]

print("Release order:")

for priority, job in priority_scheduler(jobs):
    print(job, "- Priority:", priority)
