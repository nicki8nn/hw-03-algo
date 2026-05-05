import timeit
import random

# 1. Сортування вставками (ефективне для малих масивів)
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

# 2. Сортування злиттям (стабільно швидке для великих масивів)
def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Підготовка даних
sizes = [100, 1000, 5000]
data_sets = {size: [random.randint(0, size) for _ in range(size)] for size in sizes}

print(f"{'Алгоритм':<20} | {'100 елем.':<10} | {'1000 елем.':<10} | {'5000 елем.':<10}")
print("-" * 60)

for name, func in [("Insertion Sort", insertion_sort), ("Merge Sort", merge_sort), ("Timsort (sorted)", sorted)]:
    results = []
    for size in sizes:
        test_data = data_sets[size][:]
        # Вимірюємо час виконання
        time = timeit.timeit(lambda: func(test_data), number=10)
        results.append(f"{time:.5f}")
    print(f"{name:<20} | {results[0]:<10} | {results[1]:<10} | {results[2]:<10}")