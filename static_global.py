class PRINT_FIRST:
    RUN = None

    def __del__(self):
        PRINT_FIRST.RUN = None

    @staticmethod
    def print_first():
        if PRINT_FIRST.RUN is None:
            PRINT_FIRST.RUN = [1, 2, 3]
            print("FIRST")
            return PRINT_FIRST.RUN
        else:
            print("SECONDDDDDDDDDDDDDD")
            return PRINT_FIRST.RUN


def func():
    test = PRINT_FIRST()  # create object
    for i in range(4):
        print(test.print_first())


func()

test2 = PRINT_FIRST.print_first()  # call static function
print(test2)

test3 = PRINT_FIRST.print_first()
print(test3)
