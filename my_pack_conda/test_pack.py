import contextlib
import sys
import time
from typing import Generator


@contextlib.contextmanager
def time_it(what: str) -> Generator[None, None, None]:
    t0 = time.monotonic()  # or perf_counter()
    try:
        yield
    except Exception:
        print("yoooooooooooooooooooooooooo")
    finally:
        elapsed = time.monotonic() - t0
        print(f"{what} took {elapsed}")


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
    t_init = time.time()
    print("Python Version: ", sys.version)

    var = [i for i in range(11)]
    var2 = var[::]  # return a copy
    var2[3] = 333

    print(var)

    pretty_print(var2)

    with best_print():
        print("Hello")

    with time_it("sleep function"):
        time.sleep(0.3)
        a = 1 / 0
        print(a)

    time.sleep(0.4)
    elapsed = time.time() - t_init
    print("Elapsed time: ", elapsed)


if __name__ == "__main__":
    main()
else:
    print("The main() function did not execute")
