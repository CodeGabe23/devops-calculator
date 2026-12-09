
import csv
import sys

def read_rows(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.reader(file))

if __name__ == "__main__":

    expected, actual = map(read_rows, sys.argv[1:])

    if expected != actual:
        sys.exit(f"CSV mismatch\nExpected: {expected!r}\nActual:   {actual!r}")

    print("Smoke output is good mate")
