# Version 2: Calculate the Nth Fibonacci number

n = int(input("Enter the position (N): "))

a = 0
b = 1

for i in range(n):
    a, b = b, a + b

print("Fibonacci number at position", n, ":", a)