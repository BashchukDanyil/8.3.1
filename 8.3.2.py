from wsgiref.simple_server import server_version


def func_a(x, n):
    current_x = -x
    for i in range(2, n + 1):
        current_x = current_x * -x * (i - 1) / i
    return current_x

def func_b(n):
    return 2 / (n + 1)

def func_c(x, n):
    current_x1 = 1 + x * x
    current_x = (1 + x * x)** 2 - x ** 2
    for i in range(3, n + 1):
        current_x = (1 + x **2) * current_x - x*x * current_x1
    return current_x

def func_d(n):
    a1 = 0
    a2 = 1
    current_a = 1
    current_s = 4
    for i in range(3, n + 1):
        current_s = current_s + current_a * 2 ** i
        save = current_a
        current_a = a2 + i * a1
        a1 = a2
        a2 = save
    return current_s

def factorial(n):
    current_n = 1
    for i in range(2, n + 1):
        current_n = current_n * i
    return current_n

def func_e(x, n):
    current_x = 1
    for i in range(2, 2 * n + 1, 2):
        current_x += (x ** i) / factorial(i)
    return current_x



if __name__ == '__main__':
    print(func_a(1, 4))
    print(func_b(4))
    print(func_c(3, 4))
    print(func_d(4))
    print(func_e(4, 10))
