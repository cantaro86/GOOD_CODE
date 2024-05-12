# %%
import os
import subprocess
import sys

print("version: ")
print(sys.version)
print("pwd: ")
print(os.getcwd())


def printa(x):
    print("x = ", x)
    return 0


def show(*args, **kwargs):
    for i in args:
        print("iteration ", i)
    for i, j in kwargs.items():
        print(f"key = {i}, value = {j}")


b = 50 + 1
print(b)


#  %%
print("Python is here: ", flush=True)
py_path = subprocess.check_output("which python", shell=True)
print(py_path.decode("UTF-8"))  # returns a bite string, needs decoding

# %%
phrase = ["printed", "with", "a", "dash", "in", "between"]
for word in phrase:
    print(word, end="-")
print("them")

print("cats", "dogs", "mice", sep=",")

for i in range(2):
    printa(i)

printa(os.getcwd())

show(1, 2, 3)
show(a=11, b=12, c=13)

var2 = 3 // 2
var3 = -3 // 2

print(var2)
print(var3)

# %%
