# Given an array of integers, calculate the ratios 
# of its elements that are , , and . Print the decimal value 
# of each fraction on 
# a new line with 6 places after the decimal.

#!/bin/python3

import math
import os
import random
import re
import sys

def plusMinus(arr):
    pos = 0
    neg = 0
    zero = 0
    n = len(arr)

    for i in arr:
        if i > 0:
            pos += 1
        elif i < 0:
            neg += 1
        else:
            zero += 1

    print(pos/n)
    print(neg/n)
    print(zero/n)

if __name__ == '__main__':
    n = int(input().strip())
    arr = list(map(int, input().rstrip().split()))
    plusMinus(arr)