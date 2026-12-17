
# Write data into a file
with open("student.txt", "w") as file:
    file.write("Harini")

# Read data from the file
with open("student.txt", "r") as file:
    data = file.read()

print("Student Name:", data)
