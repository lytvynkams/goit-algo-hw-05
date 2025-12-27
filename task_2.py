def binary_search_upper(arr, x):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if arr[mid] < x:
            low = mid + 1
        else:
            upper_bound = arr[mid]  # потенційна верхня межа
            high = mid - 1

    return (iterations, upper_bound)


# Тестування

if __name__ == "__main__":
    arr = [0.5, 1.2, 2.7, 3.3, 4.1, 5.8, 7.0]

    x = 3.0
    iterations, upper = binary_search_upper(arr, x)
    print(f"x={x}, Кількість ітерацій={iterations}, Верхня межа={upper}")

    x2 = 4.1
    iterations2, upper2 = binary_search_upper(arr, x2)
    print(f"x={x2}, Кількість ітерацій={iterations2}, Верхня межа={upper2}")

    x3 = 6.0
    iterations3, upper3 = binary_search_upper(arr, x3)
    print(f"x={x3}, Кількість ітерацій={iterations3}, Верхня межа={upper3}")