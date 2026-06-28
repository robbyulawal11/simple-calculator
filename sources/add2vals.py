import sys

import calc


def main():
    try:
        value1 = int(sys.argv[1])
        value2 = int(sys.argv[2])
    except (IndexError, ValueError):
        print("Penggunaan: add2vals.py <angka1> <angka2>")
        sys.exit(1)

    print(calc.calc(value1, value2))


if __name__ == "__main__":
    main()
