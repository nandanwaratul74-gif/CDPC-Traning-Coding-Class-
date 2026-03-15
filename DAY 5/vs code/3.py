# Check leap year 
year=int(input("Enter Year:"))
if year%100!=0:
   if year%4==0:
      print("Non Century leap Year")
   else:
       print("Not leap year")
else:
   if year%400==0:
      print("Century Leap year")
   else:
      print("Not leap year")      