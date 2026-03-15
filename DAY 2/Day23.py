no=int(input("Enter no:"))
rev=0
while no>0:
    rem=0%10
    rev=rev*10+rem
    no=no//10

if temp==rev:
    print("Palindrome no")
else:
    print("Not a palindrome no")



