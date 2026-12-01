# Version 3: Generate Fibonacci numbers within a range

start = int(input("Enter starting position: "))
end = int(input("Enter ending position: "))

a = 0
b = 1

for i in range(end + 1):
    if i >= start:
        print(a, end=" ")

    a, b = b, a + b