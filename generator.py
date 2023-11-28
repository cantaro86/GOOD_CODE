import logging

import numpy as np

logging.basicConfig(level=logging.DEBUG)


class Seq_of_num:
    def __init__(self, start=0):
        self.curr = start

    def __next__(self):
        curr = self.curr
        self.curr += 1
        return curr

    def __iter__(self):
        return self


def sequence(start=0):
    while True:
        yield start
        start += 1


var = "Heyla"

# for i,l in enumerate(var):
#     print(i, l)

for i, l in zip(Seq_of_num(), var):
    print(i, l)

for i, l in zip(sequence(), var):
    print(i, l)


########################################################################
def _iterate_array2d(array2d):
    for i, row in enumerate(array2d):
        for j, cell in enumerate(row):
            yield (i, j), cell


def search_nested(array, desired_value):
    try:
        coord = next(
            coord for (coord, cell) in _iterate_array2d(array) if cell == desired_value
        )
    except StopIteration as e:
        raise ValueError(f"{desired_value} not found") from e
    logging.info("value %r found at [%i, %i]", desired_value, *coord)
    return coord


A = np.arange(0, 15).reshape((3, 5))

print(A)
print(search_nested(A, 14))
