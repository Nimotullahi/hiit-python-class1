first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
age = input("Enter your age: ")

file_name = "files/person.txt"
with open(file_name, "w") as data:
    data.write(f"First Name: {first_name}\n")
    data.write(f"Last Name: {last_name}\n")
    data.write(f"Age: {age}\n")