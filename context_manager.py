import contextlib
import sys


class print_decorator(contextlib.ContextDecorator):
    def __enter__(self):
        print("Entering the function")
        return self

    def __exit__(self, *exc):
        print("Exiting the function")


@print_decorator()
def pretty_print(x):
    print(x)


@contextlib.contextmanager
def best_print():
    try:
        print("Next function is the best: ")
        yield
    finally:
        print("Memento mori")


def main():
    print("Python Version: ", sys.version)

    var = [i for i in range(11)]
    var2 = var[::]  # return a copy
    var2[3] = 333

    print(var)

    pretty_print(var2)

    with best_print():
        print("Hello")


if __name__ == "__main__":
    main()
else:
    print("The main() function did not execute")
