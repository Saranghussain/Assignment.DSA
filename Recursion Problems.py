# 1. Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# 2. Fibonacci using recursion
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Sum of array elements using recursion
def sum_array(arr, n):
    if n == 0:
        return 0
    return arr[n - 1] + sum_array(arr, n - 1)


# 4. Check if array is sorted using recursion
def is_sorted(arr, n):
    if n == 1:
        return True
    if arr[n - 1] < arr[n - 2]:
        return False
    return is_sorted(arr, n - 1)


# 5. Find minimum using recursion
def find_min(arr, n):
    if n == 1:
        return arr[0]
    return min(arr[n - 1], find_min(arr, n - 1))


# 6. Find maximum using recursion
def find_max(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], find_max(arr, n - 1))


def main():
    # 1. Factorial of 5
    print("Factorial of 5:", factorial(5))

    # 2. Fibonacci number at position 6
    print("Fibonacci at position 6:", fibonacci(6))

    # 3. Sum of array elements
    arr1 = [2, 4, 6, 8]
    print("Sum of array elements:", sum_array(arr1, len(arr1)))

    # 4. Check if array is sorted
    arr2 = [3, 5, 7, 9]
    print("Is array sorted?", is_sorted(arr2, len(arr2)))

    # 5. Minimum and Maximum element
    print("Minimum element:", find_min(arr1, len(arr1)))
    print("Maximum element:", find_max(arr1, len(arr1)))


if __name__ == "__main__":
    main()
