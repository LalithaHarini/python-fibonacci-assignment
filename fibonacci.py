
# Version 1: Generate first 30 Fibonacci numbers

a = 0
b = 1

fibonacci = []

for i in range(30):
    fibonacci.append(a)

    a, b = b, a + b

print("First 30 Fibonacci numbers:")
print(", ".join(map(str, fibonacci)))
