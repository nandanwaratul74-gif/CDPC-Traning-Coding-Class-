# Check number is Armstrong or not (using count logic)

no = int(input("Enter no: "))
temp = no
count = 0

# count digits
while temp > 0:
    temp = temp // 10
    count = count + 1

temp = no
sum = 0

# Armstrong logic
while temp > 0:
    rem = temp % 10
    sum = sum + rem**count
    temp = temp // 10

if sum == no:
    print("Armstrong no")
else:
    print("Not Armstrong no")