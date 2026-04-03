# ==========================================
# Завдання 1. Визначення функції вищого порядку
# ==========================================
def apply(func, x):
    return func(x)

print(f"Task 1: {apply(lambda x: x * 2, 5)}")
print(f"Task 1: {apply(lambda x: x + 10, 5)}")


# ==========================================
# Завдання 2. Передача поведінки
# ==========================================
def calculate(operation, a, b):
    return operation(a, b)

print(f"Task 2 (Додавання): {calculate(lambda x, y: x + y, 5, 3)}")
print(f"Task 2 (Множення): {calculate(lambda x, y: x * y, 5, 3)}")
print(f"Task 2 (Степінь): {calculate(lambda x, y: x ** y, 2, 3)}")


# ==========================================
# Завдання 3. Узагальнення обробки списку
# ==========================================
def transform(data, func):
    return [func(x) for x in data]

data_list = [1, 2, 3, 4]
print(f"Task 3 (Transform x*2): {transform(data_list, lambda x: x * 2)}")


# ==========================================
# Завдання 4. Універсальна функція обробки
# ==========================================
def process(data, transform_func, predicate_func):
    return [transform_func(x) for x in data if predicate_func(x)]

# парні числа піднесені до квадрату
res_process = process([1, 2, 3, 4, 5, 6], lambda x: x**2, lambda x: x % 2 == 0)
print(f"Task 4 (Even squares): {res_process}")


# ==========================================
# Завдання 5. Реалізація map
# ==========================================
def map_custom(func, data):
    return [func(x) for x in data]


# ==========================================
# Завдання 6. Реалізація filter
# ==========================================
def filter_custom(func, data):
    return [x for x in data if func(x)]


# ==========================================
# Завдання 7. Реалізація reduce
# ==========================================
def reduce_custom(func, data, initial):
    acc = initial
    for x in data:
        acc = func(acc, x)
    return acc


# ==========================================
# Завдання 8. Комбінування
# ==========================================
# Сума квадратів чисел [1,2,3,4]
combined_res = reduce_custom(
    lambda acc, x: acc + x,
    map_custom(lambda x: x*x, [1, 2, 3, 4]),
    0
)
print(f"Task 8 (Sum of squares): {combined_res}")


# ==========================================
# Завдання 9. Генератор функцій
# ==========================================
def multiplier(n):
    return lambda x: x * n

times5 = multiplier(5)
print(f"Task 9: multiplier(5)(10) = {times5(10)}")


# ==========================================
# Завдання 10. Closure (Замикання)
# ==========================================
def make_filter(n):
    # Повертаємо функцію, яка перевіряє чи число більше за n
    return lambda x: x > n

greater_than_10 = make_filter(10)
print(f"Task 10 (15 > 10?): {greater_than_10(15)}")
print(f"Task 10 (5 > 10?): {greater_than_10(5)}")


# ==========================================
# Завдання 11. Compose (Композиція двох)
# ==========================================
def compose(f, g):
    # f(g(x))
    return lambda x: f(g(x))

add_5 = lambda x: x + 5
mul_2 = lambda x: x * 2

# (x * 2) + 5
f_composed = compose(add_5, mul_2)
print(f"Task 11: (10 * 2) + 5 = {f_composed(10)}")


# ==========================================
# Завдання 12. Розширена композиція (багатьох)
# ==========================================
def compose_many(*funcs):
    def inner(x):
        res = x
        for f in reversed(funcs):
            res = f(res)
        return res
    return inner

# (x + 1) * 2 ** 2
c_many = compose_many(lambda x: x**2, lambda x: x*2, lambda x: x+1)
print(f"Task 12: ((5+1)*2)^2 = {c_many(5)}")


# ==========================================
# Завдання 13. Pipeline
# ==========================================
def pipeline(data, steps):
    result = data
    for step in steps:
        result = step(result)
    return result

pipe_res = pipeline(
    [1, 2, 3, 4, 5],
    [
        lambda xs: list(filter(lambda x: x % 2 == 0, xs)),
        lambda xs: list(map(lambda x: x * x, xs))
    ]
)
print(f"Task 13 (Pipeline Even Squares): {pipe_res}")


# ==========================================
# ПЕРЕВІРКА
# ==========================================
if __name__ == "__main__":
    print("\n--- Завдання виконані успішно ---")