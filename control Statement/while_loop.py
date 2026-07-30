number = 1

while number < 11:
    print(number) 
    number = number + 1 

condition = True

while condition:
    a = int(input("Enter a number"))
    b = int(input("Enter another number"))
    add = a + b
    print(f"{a} + {b} = {add}") 

    print("...........")
    print("Do you still want to calculate?")
    print("............")
    response = input("To countinue enter 'yes'")
    if response.lower()== "yes":
        condition = True
    else:
        condition = False 