def caching_fibonacci():
    # Створення пустого словника
    cache = {}
    # Внутрішня функція
    def fibonacci(n: int):
        # Обробка помилок
        if not isinstance(n, int) or n < 0:
            return 'Введіть додатнє ціле число'
        # Якщо число вже існує - одразу повертаємо його
        if n in cache:
            return cache[n]
        # Основний розрахунок
        if n == 0:
            return 0   
        elif n == 1:
            return 1
        else:
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            # Повертаємо значення зі словника
            return cache[n]
    # Повертаємо внутрішню функцію    
    return fibonacci


# Отримуємо функцію fibonacci
fib = caching_fibonacci()

# Використовуємо функцію fibonacci для обчислення чисел Фібоначчі
print(fib(10))  # Виведе 55
print(fib(15))  # Виведе 610
