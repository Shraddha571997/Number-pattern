def diamond_number_pattern(n):
    print("\n🔹 Diamond Number Pyramid 🔹")
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
    for i in range(n - 1, 0, -1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def right_aligned_triangle(n):
    print("\n🔹 Right-Aligned Number Triangle 🔹")
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(j) for j in range(1, i + 1)))

def inverted_number_pyramid(n):
    print("\n🔹 Inverted Number Pyramid 🔹")
    for i in range(n, 0, -1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def number_square_with_diagonal(n):
    print("\n🔹 Number Square with Diagonal 🔹")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == j:
                print("*", end=" ")
            else:
                print(j, end=" ")
        print()

def pascal_triangle(n):
    print("\n🔹 Pascal's Triangle 🔹")
    for i in range(n):
        print(" " * (n - i), end="")
        num = 1
        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)
        print()

if __name__ == "__main__":
    while True:
        print("\n🔢 Number Pattern Generator 🔢")
        print("Choose a pattern to display:")
        print("1. Diamond Number Pyramid")
        print("2. Right-Aligned Triangle")
        print("3. Inverted Number Pyramid")
        print("4. Number Square with Diagonal")
        print("5. Pascal’s Triangle")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
            if choice == 6:
                print("👋 Exiting... Goodbye!")
                break

            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("⚠️ Please enter a positive number of rows.")
                continue

            if choice == 1:
                diamond_number_pattern(rows)
            elif choice == 2:
                right_aligned_triangle(rows)
            elif choice == 3:
                inverted_number_pyramid(rows)
            elif choice == 4:
                number_square_with_diagonal(rows)
            elif choice == 5:
                pascal_triangle(rows)
            else:
                print("⚠️ Invalid choice. Please select from 1 to 6.")

            # ⏸️ Pause here so you can take screenshot
            input("\n📸 Press Enter after taking screenshot...")

        except ValueError:
            print("⚠️ Invalid input. Please enter integer values only.")
