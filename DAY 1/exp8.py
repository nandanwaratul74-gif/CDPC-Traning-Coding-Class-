# Accept Basic Salary & Calculate Gross Salary where TA=15%,DA=23%,HRA=40%
bs = int(input("Enter Salary: "))

TA = bs * 15 / 100
DA = bs * 23 / 100
HRA = bs * 40 / 100

GS = bs + TA + DA + HRA

print("Gross Salary:", GS)