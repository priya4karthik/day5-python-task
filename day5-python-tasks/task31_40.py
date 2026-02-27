# --- FEBRUARY 27 PYTHON LOGIC TASKS (31-40) ---
import json
import csv
import os

# ---------------------------------------------------------
print("TASK 31: Word Frequency in a File")
content = "python is easy python is powerful"
with open("test.txt", "w") as f: f.write(content)

word_to_find = "python"
with open("test.txt", "r") as f:
    text = f.read()
    count = text.split().count(word_to_find)
print(f"File Content: '{content}'")
print(f"Word '{word_to_find}' appears: {count} times")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 32: Copy Content Without Overwriting (Append Mode)")
with open("source.txt", "w") as f: f.write("Hello World! ")
with open("dest.txt", "w") as f: f.write("Existing Data. ")

with open("source.txt", "r") as f_src:
    data = f_src.read()
with open("dest.txt", "a") as f_dest:
    f_dest.write(data)

with open("dest.txt", "r") as f: print(f"Destination Content: {f.read()}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 33: Handle ZeroDivisionError")
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 34: Custom Exception for Invalid Age")
class InvalidAgeError(Exception): pass

def check_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError(f"Age {age} is not valid!")
    return f"Age {age} accepted."

try:
    print(check_age(25))
    print(check_age(-5))
except InvalidAgeError as e:
    print(e)
print("-" * 50)

# ---------------------------------------------------------
print("TASK 35: Read CSV and Filter Salary > 50000")
data = [["Name", "Salary"], ["Alice", 60000], ["Bob", 40000], ["Charlie", 75000]]
with open("emp.csv", "w", newline="") as f:
    csv.writer(f).writerows(data)

print("High Salary Employees:")
with open("emp.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["Salary"]) > 50000:
            print(f"{row['Name']}: {row['Salary']}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 36: Safely Handle FileNotFoundError")
def read_safe(filename):
    try:
        with open(filename, "r") as f: return f.read()
    except FileNotFoundError:
        return "Error: The file does not exist!"

print(read_safe("missing_file.txt"))
print("-" * 50)

# ---------------------------------------------------------
print("TASK 37: Create a Log File for Errors")
try:
    x = 1 / 0
except Exception as e:
    with open("error.log", "a") as log:
        log.write(f"Error occurred: {e}\n")
    print("Error logged to 'error.log'")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 38: Parse JSON File and Display Fields")
user_json = '{"name": "Gemini", "role": "AI", "version": 3.0}'
user_data = json.loads(user_json)
print(f"JSON Data: {user_data}")
print(f"Name: {user_data['name']}, Role: {user_data['role']}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 39: Retry File Reading (3 Times)")
import time
def retry_read(filename):
    for i in range(3):
        try:
            with open(filename, "r") as f: return f.read()
        except FileNotFoundError:
            print(f"Attempt {i+1} failed. Retrying...")
            time.sleep(0.5)
    return "Failed after 3 retries."

print(retry_read("ghost.txt"))
print("-" * 50)

# ---------------------------------------------------------
print("TASK 40: Append User Input to a File")
user_input = "New entry from user" # Simulating input
with open("user_data.txt", "a") as f:
    f.write(user_input + "\n")
print(f"Appended '{user_input}' to user_data.txt")
# Cleanup temporary files
for f in ["test.txt", "source.txt", "dest.txt", "emp.csv", "error.log", "user_data.txt"]:
    if os.path.exists(f): os.remove(f)
print("-" * 50)