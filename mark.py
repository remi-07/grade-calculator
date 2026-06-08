import numpy as np
name = input("Enter your name:")
math = int(input("Enter your maths mark:"))
chem = int(input("Enter your chemistry mark:"))
phy = int(input("Enter your physics mark:"))
total = math + chem + phy
avg = (math + chem + phy) / 3
print("the total in the three subjects are:", total)
print("the average in three subjects are:", avg)
if avg>=90:
    print("A+ grade")
elif avg>=80:
    print("A grade")
elif avg>=70:
    print("B+ grade")
elif avg>=60:
    print("B grade")
elif avg>=50:
    print("C grade")
else:
    print("U grade")