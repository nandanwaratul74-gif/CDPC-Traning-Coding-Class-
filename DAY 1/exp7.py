# accept 9 digit no & find sum of 1st and last digit (in 3 steps)
no = int(input("Enter 9 digit number: "))

last = no % 10
first = no // 100000000

sum = first + last
print(sum)