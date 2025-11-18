import os
from functools import reduce
from operator import mul

import numpy as np
import psutil

process = psutil.Process(os.getpid())
print("PID ", os.getpid())

shape = (1024, 1024, 1024, 1)
print("total size = ", reduce(mul, shape), "bytes, equivalent to", 2**30)
print("total size in MB = ", reduce(mul, shape) / 1024**2)

mem_now = process.memory_info().rss / 1024**2  # in MB

arr = np.ones(shape=shape, dtype=np.uint8)  # 8 bit uint = 1 byte.

# Memory profiling in MB -> 1024**2
mem_then = process.memory_info().rss / 1024**2  # in MB

print(f"Memory before {mem_now} MB, memory after {mem_then} MB")
print("Memory difference ", mem_then - mem_now)  # the allocated memory in MB is 1024
