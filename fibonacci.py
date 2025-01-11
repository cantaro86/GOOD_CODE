def fib1():
    a = 0
    b = 1

    while True:
        yield a
        a, b = b, a + b


for i, j in enumerate(fib1()):
    print(i, j)
    if i > 5:
        break


def fib2(n: int, look: dict = None):
    if look is None:
        look = {0: 0, 1: 1}

    if n not in look:
        return fib2(n - 1, look) + fib2(n - 2, look)
    else:
        return look[n]


for i in range(7):
    print(i, fib2(i))
