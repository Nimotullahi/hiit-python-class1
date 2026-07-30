"""
collect a number from a user 
decode whether it is positive negative or zero
"""

number = int(input("Enter a number: "))
if number > 0:
    print ("The number is positive")

elif number < 0: 
    print("The number is negative")

else:
    print("The number is zero")

print("Program complete")