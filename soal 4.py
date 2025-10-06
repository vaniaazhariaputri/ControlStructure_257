print("=== Print Odd Numbers up to n ===")

n = int(input("Enter the value of n: "))

if n <= 0:
    print("Please enter a positive integer greater than 0.")
else:
    print(f"Odd numbers from 1 up to {n}:")
    for num in range(1, n+1):
        if num % 2 != 0:
            print(num, end=" ")
    print()  # for newline
