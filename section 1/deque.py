from collections import deque
import time

data = deque([])

start = time.time()

for i in range(200000):
  data.insert(0, i)

while data:
  data.pop()

end = time.time()

print(f"{end - start:.6f} seconds")