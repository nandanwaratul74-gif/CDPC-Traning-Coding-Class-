count = 0

for no in range(1, 10001):
    temp = no
    digits = len(str(no))
    sum = 0

    while temp > 0:
        rem = temp % 10
        sum = sum + rem ** digits
        temp = temp // 10

    if sum == no:
        print(no)
        count += 1

print("Total Armstrong numbers:", count)