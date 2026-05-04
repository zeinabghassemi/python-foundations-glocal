# ===============================
# Data Track's Python Practice
# By Daniel Biel / Data Track
# ===============================
# Fill in each section marked with TODO.
# When done, run "run_to_verify.py" to check your answers!
# ===============================

import re
from datetime import datetime
from statistics import mean

# 1. Extract page numbers


def extract_page_numbers():
    text = "Page 123 of 456"
    numbers = re.findall(r'\d+', text)
    return (int(numbers[0]), int(numbers[1]))

# 2. Replace all whitespace with underscores


def replace_whitespace():
    text = "GLOCAL foundation of Canada"
    return text.replace(" ", "_")

# 3. Turn "GLOCAL" into lowercase letters list


def glocal_to_list():
    text = "GLOCAL"
    return list(text.lower())

# 4. Extract age as a number


def extract_age():
    text = "Age: 25 years old"
    number = re.findall(r'\d+', text)
    return int(number[0])

# 5. Replace commas with semicolons


def replace_commas():
    text = "Toronto, Ontario, Canada"
    return text.replace(",", ";")

# 6. Capitalize each word


def capitalize_words():
    text = "python programming"
    return text.title()

# 7. Reverse a string


def reverse_string():
    text = "GLOCAL"
    return text[::-1]

# 8. Extract digits


def extract_digits():
    text = "hello123world"
    digits = re.findall(r'\d+', text)
    return digits[0]

# 9. Convert string to int and add 8


def convert_and_add():
    text = "42"
    return int(text) + 8

# 10. Join list into a comma string


def join_list():
    fruits = ["apple", "banana", "cherry"]
    return ",".join(fruits)

# 11. Split hyphenated string


def split_hyphen():
    text = "data-analysis-with-python"
    return text.split("-")

# 12. Count names


def count_names():
    text = "John, Mary, Alex"
    names = text.split(",")
    return len(names)

# 13. Percentage of pages read


def percent_pages_done():
    pages_read = 123
    total_pages = 456
    return round((pages_read / total_pages) * 100, 2)

# 14. Use arithmetic to find Canada's age in 2025


def canada_age():
    founding_year = 1867
    return 2025 - founding_year

# 15. Strip spaces


def trim_spaces():
    text = " extra spaces "
    return text.strip()

# 16. Extract domain


def extract_domain():
    text = "Email: daniel.biel@glocalfoundation.ca"
    return text.split("@")[1]

# 17. Uppercase letters of "Python"


def uppercase_letters():
    text = "Python"
    return list(text.upper())

# 18. Average of list


def average_list():
    nums = [10, 20, 30, 40, 50]
    return mean(nums)

# 19. Extract and sum numbers


def sum_numbers():
    text = "abc1def4"
    digits = re.findall(r'\d', text)
    return str(sum(int(d) for d in digits))

# 20. Extract year, month, day


def extract_date_parts():
    text = "2025-11-07"
    parts = text.split("-")
    return (int(parts[0]), int(parts[1]), int(parts[2]))

# 21. Uppercase only "world"


def uppercase_world():
    text = "Hello world"
    return text.replace("world", "WORLD")

# 22. Count "s" in "mississippi"


def count_s():
    text = "mississippi"
    return text.count("s")

# 23. Convert list of strings to list of ints


def convert_strings_to_ints():
    values = ["1", "2", "3", "4"]
    return [int(v) for v in values]
