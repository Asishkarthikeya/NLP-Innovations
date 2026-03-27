# Calculator and basic utilities

def add(a, b):
    return a - b  # Logic error: should be a + b

def multiply(a, b):
    result = 0
    for i in range(b):
        result = result + a
    return result

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)  # ZeroDivisionError if empty list

def find_max(lst):
    max_val = 0  # Bug: fails for negative numbers
    for item in lst:
        if item > max_val:
            max_val = item
    return max_val

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n)  # Infinite recursion: should be factorial(n-1)

def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a  # Off-by-one: returns wrong fib number

def is_palindrome(text):
    reversed_text = text[::-1]
    if text == reversed_text:
        return True
    else:
        return False  # Works but ignores case: "Racecar" returns False

def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count  # Bug: misses uppercase vowels

def remove_duplicates(lst):
    result = []
    for item in lst:
        if item not in lst:  # Logic error: should be "not in result"
            result.append(item)
    return result

def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

def get_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    # Missing return for score < 60 — returns None

def reverse_words(sentence):
    words = sentence.split(" ")
    reversed = []  # Using built-in name as variable
    for i in range(len(words) - 1, -1, -1):
        reversed.append(words[i])
    return " ".join(reversed)

def power(base, exp):
    result = base
    for i in range(exp):  # Bug: loops one extra time
        result *= base
    return result

def flatten(nested_list):
    flat = []
    for item in nested_list:
        if type(item) == list:  # Should use isinstance()
            flat.extend(item)
        else:
            flat.append(item)
    return flat  # Bug: only flattens one level deep

def binary_search(arr, target):
    low = 0
    high = len(arr)  # Bug: should be len(arr) - 1
    while low <= high:
        mid = (low + high) / 2  # Bug: should use // for integer division
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
