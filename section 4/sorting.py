def bubble_sort(arr):
  for i in range(len(arr)):
    for j in range(len(arr) - 1 - i):
      if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
  return arr

def selection_sort(arr):
  for i in range(len(arr)):
    min_idx = i
    for j in range(i + 1, len(arr)):
      if arr[j] < arr[min_idx]:
        min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
  return arr

def insertion_sort(arr):
  for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
    arr[j + 1] = key
  return arr

def merge_sort(arr):
  if len(arr) <= 1:
    return arr

  middle = len(arr) // 2

  left = arr[:middle]
  right = arr[middle:]

  sorted_left = merge_sort(left)
  sorted_right = merge_sort(right)
  
  return merge(sorted_left, sorted_right)

def merge(a, b):
  result = []

  i, j = 0, 0
  while i < len(a) and j < len(b):
    if a[i] < b[j]:
      result.append(a[i])
      i += 1
    else:
      result.append(b[j])
      j += 1

  result.extend(a[i:])
  result.extend(b[j:])

  return result

def quicksort(arr, left=0, right=None):
  if right is None:
    right = len(arr) - 1

  if left < right:
    p = partition(arr, left, right)    

    quicksort(arr, left, p-1)
    quicksort(arr, p+1, right)

  return arr

def partition(data, left=0, right=None):
  if right is None:
    right = len(data) - 1

  pivot = data[left] #potentially bad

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

arr = [64, 34, 25, 12, 22]
print("bubble sort", bubble_sort(arr[:]))
print("selection sort", selection_sort(arr[:]))
print("insertion sort", insertion_sort(arr[:]))
print("merge sort", merge_sort(arr[:]))
print("quicksort", quicksort(arr[:]))