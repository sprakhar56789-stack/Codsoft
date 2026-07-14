import random
import string

print("===== PASSWORD GENERATOR =====")

# User input
length = int(input("Enter the desired password length: "))

# Character sets
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
digits = string.digits
symbols = string.punctuation

# Ask user for password complexity
print("\nChoose the characters to include:")
use_upper = input("Include Uppercase Letters? (y/n): ").lower() == "y"
use_lower = input("Include Lowercase Letters? (y/n): ").lower() == "y"
use_digits = input("Include Numbers? (y/n): ").lower() == "y"
use_symbols = input("Include Special Characters? (y/n): ").lower() == "y"

characters = ""

if use_upper:
    characters += uppercase
if use_lower:
    characters += lowercase
if use_digits:
    characters += digits
if use_symbols:
    characters += symbols

if characters == "":
    print("Error: You must select at least one character type.")
else:
    password = "".join(random.choice(characters) for _ in range(length))
    print("\nGenerated Password:", password)