# dictionary = {
#     "abc123": "https://www.example.com/articles/getting-started-with-python",
#     "xyz789": "https://docs.python.org/3/tutorial/datastructures.html",
#     "qwe456": "https://github.com/torvalds/linux",
#     "zxc999": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
#     "mnb234": "https://stackoverflow.com/questions/11227809/why-is-processing-a-sorted-array-faster"
# }

# for key, value in dictionary.items():
#   if value == "https://www.example.com/articles/getting-started-with-python":
#     print("value found, key is", key)

# value_to_key = {value : key for key, value in dictionary.items()}

# key = value_to_key.get("https://www.example.com/articles/getting-started-with-python")
# print(key)

data = [43, 23, 4545, 878, 23, 12, -32, 54, -545, 767, 989, 340, 23, 56456, 34, 23, 54, 9000] 

data.sort()
print(data)

def binary_search(data, target):
  left, right = 0, len(data)-1

  while left <= right:
    mid = (left + right) // 2
    if data[mid] == target:
      return (True, mid)
    elif data[mid] < target:
      left = mid + 1
    else:
      right = mid - 1

  return (False, left)

result = binary_search(data, 12)

if(result[0] == False):
  data.insert(result[1], 12)

print(data)