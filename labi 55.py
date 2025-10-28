while True:
    try:
        A = int(input("Введите число A: "))
        B = int(input("Введите число B (больше A): "))
        if A >= B:
            print("Ошибка: B должно быть больше A! Попробуй снова.")
            continue
        break
    except ValueError:
        print("Ошибка: введи целые числа!")

numbers = list(range(B - 1, A, -1))
N = len(numbers)

print("Числа между A и B в порядке убывания:", numbers)
print("Количество этих чисел N =", N)
