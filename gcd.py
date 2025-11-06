def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Пример
if __name__ == "__main__":
    print("НОД 24 и 36:", gcd(24, 36))
