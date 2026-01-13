import sys

if len(sys.argv) == 2:
     print("Usage: python script.py <argument>")
    
else:
    age = int(input("Enter the age: "))
    if age <= 18:
        print("Not eligible for voting")
    else:
        print("Eligible for voting")