print("=== Deret Fibonacci ===")

n = int(input("Masukkan jumlah suku (n): "))

if n <= 0:
    print("Masukkan angka positif lebih dari 0.")
else:
    a, b = 0, 1
    count = 0

    print("Deret Fibonacci:")
    while count < n:
        print(a, end=" ")
        a, b = b, a + b
        count += 1

    print()  # untuk baris baru setelah selesai
    