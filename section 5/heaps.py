import heapq

# arr = [3, 1, 4, 1, 5, 9, -2, 6]
# arr = [-i for i in arr]
# print(arr)
# heapq.heapify(arr)

# print(arr)

# k=3
# for i in range(k):
#   print(-(heapq.heappop(arr)))


# arr = [3, 1, 4, 1, 5, 9, -2, 6]
# print(arr)
# heapq.heapify(arr)

# print(arr)

# k=3
# print(heapq.nlargest(k, arr))
# print(heapq.nsmallest(k, arr))

import random
arr = [random.randint(1, 100000) for _ in range(10000)]

k = 3
heap = arr[:k]

for num in arr:
  if num > heap[0]:
    heapq.heapreplace(heap, num)

print(sorted(heap, reverse=True))

