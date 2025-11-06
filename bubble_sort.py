def bubble_sort(arr):
    steps = []
    n = len(arr)
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            steps.append(arr.copy())
    return arr, steps

# Пример
if __name__ == "__main__":
    arr = [5,2,9,1,5]
    sorted_arr, steps = bubble_sort(arr)
    print("Шаги сортировки:", steps)
    print("Итоговый массив:", sorted_arr)
