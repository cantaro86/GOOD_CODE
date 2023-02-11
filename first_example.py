import subprocess


def printa(x):

    print( "x = ", x )
    return 0

def show(*args):
    for i in args:
        print(i)


b = 50+1

print("Python is here: ", flush=True)
py_path = subprocess.check_output("which python", shell=True)
print( py_path.decode('UTF-8') )                 # returns a bite string, needs decoding

print(b)

phrase = ['printed', 'with', 'a', 'dash', 'in', 'between']
for word in phrase:
    print(word, end='-')
print("them")

print('cats', 'dogs', 'mice', sep=',')

for i in range(5):
    printa(i)

show(1,2,3)