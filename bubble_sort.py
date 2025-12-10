def bubble_sort(arr):
    """
    How it works:
    - Compare each pair of adjacent items
    - Swap them if they're in the wrong order
    - After each pass, the largest unsorted element "bubbles up" to its correct position
    """
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr

numbers = [64, 34, 25, 12, 22, 11, 90]
print(f"Original array: {numbers}")
sorted_numbers = bubble_sort(numbers)

print("\n" + "=" * 50)
print(f"✓ Final sorted array: {sorted_numbers}")
print("=" * 50)
