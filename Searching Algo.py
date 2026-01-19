# Iterative Binary Search
def binary_search_iterative(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# Recursive Binary Search
def binary_search_recursive(arr, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, low, mid - 1, target)
    else:
        return binary_search_recursive(arr, mid + 1, high, target)


# Recursive Linear Search
def linear_search_recursive(arr, index, target):
    if index == len(arr):
        return -1
    if arr[index] == target:
        return index
    return linear_search_recursive(arr, index + 1, target)


# Recursive Minimum
def find_min_recursive(arr, n):
    if n == 1:
        return arr[0]
    return min(arr[n - 1], find_min_recursive(arr, n - 1))


# Recursive Maximum
def find_max_recursive(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], find_max_recursive(arr, n - 1))


def main():
    arr = [3, 8, 12, 20, 25, 30]
    print("Array:", arr)

    # 1. Iterative Binary Search (20)
    index1 = binary_search_iterative(arr, 20)
    print("Iterative Binary Search: 20 found at index", index1)

    # 2. Recursive Binary Search (25)
    index2 = binary_search_recursive(arr, 0, len(arr) - 1, 25)
    print("Recursive Binary Search: 25 found at index", index2)

    # 3. Recursive Linear Search (12)
    index3 = linear_search_recursive(arr, 0, 12)
    print("Recursive Linear Search: 12 found at index", index3)

    # 4. Min and Max using recursion
    min_val = find_min_recursive(arr, len(arr))
    max_val = find_max_recursive(arr, len(arr))
    print("Minimum value:", min_val)
    print("Maximum value:", max_val)


if __name__ == "__main__":
    main()
