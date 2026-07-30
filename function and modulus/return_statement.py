def returnSomething():
    return 2 + 2

#value = returnSomething()
print(returnSomething())
print("value")

def add_three_numbers(a,b,c):
    return a + b + c
def add_four_numbers(a,b,c,d):
    add = a + b + c + d
    return add
value = add_three_numbers(10,15,19)
print(f"The sum is:{value}")

a = int(input("Enter a number:"))
b = int(input("Enter a second number:"))
c = int(input("Enter a third number:"))

the_sum = add_three_numbers(a,b,c)
print(f"The sum is: {the_sum}")