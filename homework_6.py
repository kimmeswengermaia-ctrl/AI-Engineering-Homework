
# Task 1: Factorial

n = int(input("Enter a number: "))

factorial = 1

for i in range(1, n + 1):
    factorial = factorial * i

print("Factorial:", factorial)


# Task 2: Multiplication Table

for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} * {j} = {i * j}")


# Task 3: Payment Machine

remaining = 50

while remaining > 0:
    print("Amount to pay:", remaining)

    bill = int(input("Insert a banknote: "))

    if bill == 5 or bill == 10 or bill == 20:
        remaining -= bill
    else:
        print("Insert a valid banknote")
        continue

print("Payment completed")
print("Change:", -remaining)
