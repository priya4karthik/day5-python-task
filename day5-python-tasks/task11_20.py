# --- FEBRUARY 27 PYTHON LOGIC TASKS (11-20) ---

# ---------------------------------------------------------
print("TASK 11: Invert a Dictionary (Keys become Values)")
old_dict = {'a': 1, 'b': 2, 'c': 3}
inverted_dict = {value: key for key, value in old_dict.items()}
print(f"Original: {old_dict}")
print(f"Inverted: {inverted_dict}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 12: Merge Multiple Dictionaries into One")
dict1 = {'name': 'Alice'}
dict2 = {'age': 25}
dict3 = {'city': 'Bengaluru'}
# Using unpacking operator (Python 3.5+)
merged = {**dict1, **dict2, **dict3}
print(f"Dictionaries: {dict1}, {dict2}, {dict3}")
print(f"Merged Result: {merged}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 13: Sort a Dictionary by its Values (Descending)")
scores = {'Math': 85, 'Science': 92, 'English': 78}
sorted_scores = dict(sorted(scores.items(), key=lambda item: item[1], reverse=True))
print(f"Original Scores: {scores}")
print(f"Sorted (Desc): {sorted_scores}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 14: Count Frequency of Elements Using Dictionary")
items = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
frequency = {}
for i in items:
    frequency[i] = frequency.get(i, 0) + 1
print(f"List: {items}")
print(f"Frequency: {frequency}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 15: Find Key with Maximum Value in Dictionary")
stats = {'gold': 10, 'silver': 25, 'bronze': 15}
max_key = max(stats, key=stats.get)
print(f"Stats: {stats}")
print(f"Key with Max Value: {max_key} ({stats[max_key]})")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 16: Convert Two Lists into a Dictionary")
keys = ['id', 'username', 'role']
values = [101, 'gemini_user', 'admin']
result_dict = dict(zip(keys, values))
print(f"Keys: {keys}\nValues: {values}")
print(f"Result Dictionary: {result_dict}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 17: Filter Dictionary Items (Value > 50)")
prices = {'Laptop': 800, 'Mouse': 25, 'Monitor': 150, 'Cable': 10}
filtered_prices = {k: v for k, v in prices.items() if v > 50}
print(f"All Prices: {prices}")
print(f"Items > 50: {filtered_prices}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 18: Create a Nested Dictionary (Student Records)")
students = {
    "Alice": {"Math": 90, "Science": 85},
    "Bob": {"Math": 75, "Science": 80}
}
print("Student Records:")
for name, subjects in students.items():
    print(f"{name} -> {subjects}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 19: Flatten a Nested Dictionary")
nested = {'a': 1, 'b': {'c': 2, 'd': 3}, 'e': 4}
flattened = {}
for k, v in nested.items():
    if isinstance(v, dict):
        for inner_k, inner_v in v.items():
            flattened[f"{k}_{inner_k}"] = inner_v
    else:
        flattened[k] = v
print(f"Nested: {nested}")
print(f"Flattened: {flattened}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 20: Count Occurrence of Each Character in a File")
# Note: Simulating file content with a string for the demo
file_content = "learning python is fun"
char_count = {}
for char in file_content.replace(" ", ""):
    char_count[char] = char_count.get(char, 0) + 1
print(f"Simulated File Content: '{file_content}'")
print(f"Character Frequency: {char_count}")
print("-" * 50)