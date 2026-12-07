from math import cos, sin, sqrt


def l(x, y):
    x_squared = x * x
    y_squared = y * y
    return sqrt(x_squared + y_squared)


def s(x):
    if x < 0:
        return -x
    return x


def f(n):
    total = 0
    for i in range(0, n + 1):
        square = i * i
        total = total + square
    return total / n


def g(n):
    total = 0
    for i in range(1, n + 1):
        product = 1
        for j in range(1, n + 1):
            if j != i:
                factor = i * j
                product = product * factor

        term = 3 * i + n * product
        total = total + term
    return total


def h(theta, x, y):
    first_term = cos(theta) * (x - (x * y) * x)
    second_term = sin(theta) * (y - x)
    third_term = sqrt((x + y) * x)
    return first_term + second_term + third_term
