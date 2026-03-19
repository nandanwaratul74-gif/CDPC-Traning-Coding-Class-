#In this challenge, you need to calculate and print the sum of elements 
# in an array, considering that some integers may be very large.

#!/bin/python3

import math
import os
import random
import re
import sys

def aVeryBigSum(ar):
    total = 0
    for i in ar:
        total += i
    return total

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    ar_count = int(input().strip())
    ar = list(map(int, input().rstrip().split()))

    result = aVeryBigSum(ar)

    fptr.write(str(result) + '\n')
    fptr.close()