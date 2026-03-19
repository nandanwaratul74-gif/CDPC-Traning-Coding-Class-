# This is a staircase of size N.
# Its base and height are both equal to N.
# It is drawn using # symbols and spaces.
# The last line is not preceded by any spaces.

if __name__ == '__main__':
    n = int(input())

    for i in range(1, n + 1):
        print(" " * (n - i) + "#" * i)