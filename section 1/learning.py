data = ["hello", "my", "name", "is", "Caleb"]

final = [str.upper(word) for word in reversed(data)]

print(final, data)

# linear = O(n)

# for i in range(len(data)):
#   print(i, data[i])

# for i, d in enumerate(reversed(data)):
#   print(i, d)

# for i in range(len(data)-1, -1, -1):
#   print(i, data[i])