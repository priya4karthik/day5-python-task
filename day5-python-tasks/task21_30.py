# --- FEBRUARY 27 PYTHON LOGIC TASKS (21-30) ---

# ---------------------------------------------------------
print("TASK 21: Recursive Function to Calculate Power (x^n)")
def power(x, n):
    if n == 0: return 1
    return x * power(x, n - 1)

base, exp = 2, 5
print(f"Base: {base}, Exponent: {exp}")
print(f"Result: {power(base, exp)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 22: Implement Factorial Using Recursion")
def factorial(n):
    if n == 0 or n == 1: return 1
    return n * factorial(n - 1)

num = 6
print(f"Factorial of {num} is: {factorial(num)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 23: Generate Fibonacci Series Using Recursion")
def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

limit = 10
fib_series = [fibonacci(i) for i in range(limit)]
print(f"Fibonacci series (first {limit} terms):")
print(fib_series)
print("-" * 50)

# ---------------------------------------------------------
print("TASK 24: Function Decorator to Log Execution Time")
import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution Time: {end - start:.6f} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    time.sleep(1) # Simulating a delay
    return "Finished"

print("Calling Decorated Function...")
slow_function()
print("-" * 50)

# ---------------------------------------------------------
print("TASK 25: Function with Variable Arguments (Product)")
def get_product(*args):
    res = 1
    for n in args:
        res *= n
    return res

nums = (2, 3, 4, 5)
print(f"Numbers: {nums}")
print(f"Product: {get_product(*nums)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 26: Recursive Function to Reverse a String")
def reverse_string(s):
    if len(s) == 0: return s
    return reverse_string(s[1:]) + s[0]

text = "python_logic"
print(f"Original: {text}")
print(f"Reversed: {reverse_string(text)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 27: Lambda Function to Filter Even Numbers")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Original List: {numbers}")
print(f"Even Numbers (Lambda): {evens}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 28: Higher-Order Function (Accepts Function)")
def apply_op(x, y, op):
    return op(x, y)

def multiply(a, b): return a * b
def add(a, b): return a + b

print(f"Higher-Order Add (10, 5): {apply_op(10, 5, add)}")
print(f"Higher-Order Multiply (10, 5): {apply_op(10, 5, multiply)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 29: Manual Memoization for Fibonacci")
memo = {}
def fib_memo(n):
    if n in memo: return memo[n]
    if n <= 1: return n
    memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

num_memo = 30
print(f"Fibonacci of {num_memo} with Memoization: {fib_memo(num_memo)}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 30: Password Strength Validator")
def validate_password(pwd):
    has_upper = any(c.isupper() for c in pwd)
    has_lower = any(c.islower() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    is_long = len(pwd) >= 8
    
    if all([has_upper, has_lower, has_digit, is_long]):
        return "Strong"
    return "Weak (Need Upper, Lower, Digit, and min 8 chars)"

test_pwd = "Password123"
print(f"Testing Password: '{test_pwd}'")
print(f"Strength: {validate_password(test_pwd)}")
print("-" * 50)