import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

ops_recorded = []

def count_fib_calls(n, counter):
    counter[0] += 1
    if n <= 1:
        return n
    return count_fib_calls(n - 1, counter) + count_fib_calls(n - 2, counter)

input_sizes = list(range(1, 10))
for n in input_sizes:
    counter = [0]
    count_fib_calls(n, counter)
    ops_recorded.append(counter[0])

plt.figure(figsize=(8, 6))
plt.plot(input_sizes, ops_recorded, marker='o', label='Recursive Fib Calls')
plt.plot(input_sizes, [2**n for n in input_sizes], '--', label='2^n Reference', alpha=0.5)
plt.title('Naive Fibonacci Calls vs 2^n Exponential')
plt.xlabel('Input Size (n)')
plt.ylabel('Number of Calls')
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.ylim(0, max(ops_recorded)*1.1)

ax = plt.gca()
ax.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
ax.ticklabel_format(style='plain', axis='y')

plt.show()
