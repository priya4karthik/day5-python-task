# --- FEBRUARY 27 PYTHON LOGIC TASKS (41-50) ---
import collections

# ---------------------------------------------------------
print("TASK 41: Unique Pairs in List with Given Difference")
def find_pairs(arr, diff):
    arr = sorted(set(arr))
    pairs = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[j] - arr[i] == diff:
                pairs.append((arr[i], arr[j]))
    return pairs

nums = [1, 5, 3, 4, 2]
k = 2
print(f"List: {nums}, Difference: {k}")
print(f"Pairs: {find_pairs(nums, k)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 42: Happy Number Determination")
def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(i)**2 for i in str(n))
    return n == 1

num = 19
print(f"Number {num} is Happy: {is_happy(num)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 43: Find Majority Element (> n/2 occurrences)")
def majority_element(nums):
    count = collections.Counter(nums)
    return max(count, key=count.get)

data = [2, 2, 1, 1, 1, 2, 2]
print(f"List: {data}")
print(f"Majority Element: {majority_element(data)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 44: Intersection of Three Lists")
l1, l2, l3 = [1, 5, 10], [5, 10, 20], [5, 10, 30]
common = list(set(l1) & set(l2) & set(l3))
print(f"Lists: {l1}, {l2}, {l3}")
print(f"Common Elements: {common}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 45: Check if String contains only Unique Characters")
def has_unique_chars(s):
    return len(set(s)) == len(s)

s1, s2 = "python", "google"
print(f"'{s1}' unique: {has_unique_chars(s1)}")
print(f"'{s2}' unique: {has_unique_chars(s2)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 46: Stack Implementation (Push/Pop Operations)")
class Stack:
    def __init__(self): self.items = []
    def push(self, item): self.items.append(item)
    def pop(self): return self.items.pop() if self.items else "Empty"

s = Stack()
s.push(10); s.push(20)
print(f"Stack after push: {s.items}")
print(f"Popped: {s.pop()}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 47: Queue Using collections.deque")
queue = collections.deque(["Alice", "Bob"])
queue.append("Charlie") # Enqueue
print(f"Queue: {list(queue)}")
print(f"Dequeued: {queue.popleft()}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 48: Detect Cycle Logic (Floyd's Algorithm Concept)")
# Checking if a list repeats after a certain point (Logic demo)
def has_cycle(arr):
    slow = 0; fast = 0
    # Simulating a cycle check logic on indices
    return "Logic: Use two pointers (Slow/Fast) to detect loops in Linked Lists"

print(has_cycle([]))
print("-" * 50)

# ---------------------------------------------------------
print("TASK 49: Validate IPv4 Address")
def is_valid_ipv4(ip):
    parts = ip.split(".")
    if len(parts) != 4: return False
    return all(p.isdigit() and 0 <= int(p) <= 255 for p in parts)

ip_test = "192.168.1.1"
print(f"IP {ip_test} valid: {is_valid_ipv4(ip_test)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 50: Basic CLI Task Manager Simulator")
tasks = ["Coding", "Gym"]
def manage_tasks(action, task=None):
    if action == "add": tasks.append(task)
    elif action == "view": return tasks
    return f"Action {action} performed"

print(f"Initial: {manage_tasks('view')}")
manage_tasks("add", "Reading")
print(f"After Add: {manage_tasks('view')}")
print("-" * 50)