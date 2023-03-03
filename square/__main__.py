# import create_square  # it works with python square
import sys

from square import create_square  # absolute import. Works with python -m square

# They look in different paths


def main():
    edge = sys.argv[1]
    rect = create_square.Square(int(edge))
    print("area = ", rect.area())


if __name__ == "__main__":
    main()
