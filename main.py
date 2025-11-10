lesson = input("What lesson number is this? ")
filename = lesson + ".txt"

try:
    f = open(filename, "r")  # Try to open the file for reading
    f.close()
    print("This file exists. I will append to the existing file.")
except FileNotFoundError:
    f = open(filename, "x")  # Create a new file
    f.close()
    print("This file does not exist. I will create a blank file.")

f = open(filename, "a")  # Open the file for appending

while True:
    studentname = input("Student name: ")
    if studentname == "":
        break
    else:
        f.write(studentname + "\n")

f.close()