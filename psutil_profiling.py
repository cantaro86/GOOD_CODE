import os
from functools import reduce
from operator import mul

import numpy as np
import psutil

process = psutil.Process(os.getpid())
print("PID ", os.getpid())

shape = (1024, 1024, 1024, 1)
print("total size = ", reduce(mul, shape))

mem_now = process.memory_info().rss / 1024**2

arr = np.ones(shape=shape, dtype=np.uint8)  # 8 bit uint = 1 byte.

# Memory profiling in MB -> 1024**2
mem_then = process.memory_info().rss / 1024**2

print(f"Memory now {mem_now}, memory then {mem_then}")
print("Memory difference ", mem_then - mem_now)
