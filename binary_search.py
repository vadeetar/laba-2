def binary_search(arr, target):
    left, right = 0, len(arr)-1
    steps = []
    index = -1
    while left <= right:
        mid = (left + right) // 2
        steps.append((left, mid, right))
        if arr[mid] == target:
            index = mid
            break
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return index, steps

# Пример
if __name__ == "__main__":
    arr = [1,2,3,4,5,6,7,8,9,10]
    index, steps = binary_search(arr, 7)
    print("Элемент найден на индексе:", index)
    print("Шаги поиска:", steps)
