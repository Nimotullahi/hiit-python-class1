"""
def get_grade(score):
    if score >= 70 and score <= 100:
        return "A"
    elif score >= 60 and score <= 69:
        return "B"
    elif score >= 50 and score <= 59:
        return "C"
    elif score >= 45 and score <= 49:
        return "D"
    elif score >= 40 and score <= 44:
        return "E"
    elif score >= 0 and score <= 39:
        return "F"
    else:
        return "Invalid Score"
    
#score = int(input("Enter your score"))
#grade = get_grade(score)
#print(f"Grade: {grade}")

#number = int(input("Enter a number and i will count to it:"))
#for i in range (1, number + 1):
    #print(f"{i}")

#printing even numbers from 1 - 100
print("...............")
print("Even numbers")
for even in range (2,101,2):
    print(f"{even}")

#printing odd numbers from 1 - 100
print("...........")
print("odd numbers")
for odd in range (1,101,2):
    print(f"{odd}")
"""

def print_even_numbers(start):
    for i in range (2, start + 1,2):
        print(i)

#number_to_print = int(input("Enter a number and i will print the even numbers from 1 till the number: "))
#print_even_numbers(number_to_print)

def print_odd_numbers(start):
    for i in range (1, start + 1, 2):
        print(i)

#number_to_print = int(input("Enter a number and i will print the odd numbers from 1 till the number:  "))
#print_odd_numbers(number_to_print)