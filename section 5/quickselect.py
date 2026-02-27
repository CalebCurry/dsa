import random

def partition(data, left=0, right=None):
  if right is None:
    right = len(data) - 1

  rand = random.randint(left, right)
  data[left], data[rand] = data[rand], data[left]
  pivot = data[left]

  low = left + 1
  high = right

  while low <= high:
    if data[low] < pivot:
      low += 1
    
    elif data[high] > pivot:
      high -= 1

    else:
      data[low], data[high] = data[high], data[low]
      low += 1
      high -= 1

  data[left], data[high] = data[high], data[left]
  return high

def quickselect(data, kth):
  left = 0
  right = len(data) - 1

  while left <= right:
    pivot = partition(data, left, right)
    print("Selected pivot is", pivot, "New data:", data)
    
    if pivot == kth:
      print("equal")
      return data[pivot]
    elif pivot > kth:
      print("Pivot > kth")
      right = pivot - 1
    else: # pivot < kth
      print("Pivot < kth")
      left = pivot + 1

data = [1, 45, 43, 23, 12, 43, -12]
print(sorted(data))
print(quickselect(data, 3)) #grab the 4th smallest element
print(data)
