def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def main():
    while True:
        print("\n--- DSA Mini Project ---")
        print("1. Binary Search")
        print("2. Bubble Sort")
        print("3. Fibonacci Sequence")
        print("4. Factorial")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            arr = input("Enter sorted numbers separated by spaces: ").strip().split()
            arr = list(map(int, arr))
            target = int(input("Enter number to search: "))
            index = binary_search(arr, target)
            if index != -1:
                print(f"Element found at index {index}")
            else:
                print("Element not found")

        elif choice == '2':
            arr = input("Enter numbers separated by spaces: ").strip().split()
            arr = list(map(int, arr))
            bubble_sort(arr)
            print("Sorted array:", arr)

        elif choice == '3':
            n = int(input("Enter number of Fibonacci terms: "))
            print("Fibonacci sequence (iterative):")
            for i in range(n):
                print(fibonacci_iterative(i), end=' ')
            print("\nFibonacci sequence (recursive):")
            for i in range(n):
                print(fibonacci_recursive(i), end=' ')
            print()

        elif choice == '4':
            n = int(input("Enter a number to calculate factorial: "))
            print(f"Factorial of {n} is {factorial(n)}")

        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
