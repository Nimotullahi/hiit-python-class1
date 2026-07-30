file_name = "file/wrong_name.txt"

try:
    x = 10/0
    with open(file_name, "r")as file:
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("File not found")

except ZeroDivisionError:
    print("File not found")
