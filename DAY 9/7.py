# Given a time in 12-hour AM/PM format,
# convert it to military (24-hour) time.

# Note:
# - 12:00:00AM on a 12-hour clock is 00:00:00 on a 24-hour clock.
# - 12:00:00PM on a 12-hour clock is 12:00:00 on a 24-hour clock.


#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeConversion' function below.
#
def timeConversion(s):
    # Separate the string into parts
    hour = s[:2]               # Example: "07"
    minutes_seconds = s[2:8]   # Example: ":05:45"
    meridiem = s[8:]           # Example: "PM"

    if meridiem == "AM":
        if hour == "12":
            hour = "00"
    else: # It is PM
        if hour != "12":
            # Add 12 to the hour (e.g., "07" becomes "19")
            hour = str(int(hour) + 12)
            
    return hour + minutes_seconds

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = timeConversion(s)

    fptr.write(result + '\n')

    fptr.close()
