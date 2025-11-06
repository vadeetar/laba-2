def squares_dict(start, end):
    return {i: i**2 for i in range(start, end+1)}

# Пример
if __name__ == "__main__":
    print("Словарь квадратов от 1 до 5:", squares_dict(1, 5))
