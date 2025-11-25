import random
import time

def check_for_duplicate_brute_force(data):
  for i in range(len(data)):
    for j in range(i+1, len(data)):
      if (data[i] == data[j]):
        print(i, j, data[i], data[j])
        return True
  return False

def check_for_duplicate_sort(data):
  data.sort()
  for i in range(1, len(data)):
    if data[i] == data[i-1]:
      print(i, data[i])
      return True
  return False
  
def check_for_duplicate_with_set(data):
  seen = set()
  for item in data:
    if item in seen:
      print(item)
      return True
    seen.add(item)
  return False

data = list(range(25_000))
random.shuffle(data)

start = time.perf_counter()
result = check_for_duplicate_brute_force(data)
end = time.perf_counter()
print(f'Method 1 (Brute force): Result={result}, Time={end - start:.4f}s')


start = time.perf_counter()
result = check_for_duplicate_with_set(data)
end = time.perf_counter()
print(f'Method 2 (set): Result={result}, Time={end - start:.4f}s')

start = time.perf_counter()
result = check_for_duplicate_sort(data)
end = time.perf_counter()
print(f'Method 3 (sort): Result={result}, Time={end - start:.4f}s')

