class MinHeap:
  def __init__(self, items=None):
    self.data = []
    if items:
      self.heapify(items)
  
  def heapify(self, items):
    self.data = list(items)

    # finding the last non leaf node
    # find the last leaf node -> n-1 will give last index
    # go to its parent -> (i - 1) // 2
    # substitute in n-1 for i
    # (n-1-1) // 2
    # (n-2) // 2
    # (n // 2) - 1
  
    for i in range((len(self.data) - 2) // 2, -1, -1):
      self._sift_down(i)

  def _sift_down(self, i):
    n = len(self.data)
    #Left child index:  2*i + 1
    #Right child index: 2*i + 2
    while True:
      left = (2*i) + 1
      right = (2*i) + 2

      smallest = i

      if left < n and self.data[left] < self.data[smallest]:
        smallest = left
      if right < n and self.data[right] < self.data[smallest]:
        smallest = right
      
      if smallest == i:
        break

      self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
      i = smallest

  def push(self, item):
    self.data.append(item)
    self._sift_up(len(self.data)-1)

  def pop(self):
    if not self.data:
      raise IndexError("Pop from empty heap. Get outta here")
    self.data[0], self.data[-1] = self.data[-1], self.data[0]
    item = self.data.pop()
    if self.data:
      self._sift_down(0)
    return item

  def peek(self):
    return self.data[0] if self.data else None

  def _sift_up(self, i):
    parent = (i - 1) // 2
    while i > 0 and self.data[i] < self.data[parent]:
      self.data[parent], self.data[i] = self.data[i], self.data[parent]
      i, parent = parent, (parent - 1) // 2
      
data = [50, 43, 65, 12, 540, 43, -23, 540, -54]
heap = MinHeap(data)
print(heap.data)
heap.push(-100)
print(heap.data)
print(heap.pop())
print(heap.data)
