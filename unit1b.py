
import string
import re

text = input("Enter a paragraph: ")
password = input("Enter your password: ")

# Word and sentence count
words = text.split()
sentences = re.split(r'[.!?]+', text)
sentences = [s for s in sentences if s.strip()]

print("\n--- TEXT REPORT ---")

print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

# Character breakdown
upper = 0
lower = 0
digits = 0
special = 0
spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindrome = []

for word in words:
    clean = word.strip(string.punctuation)
    if len(clean) > 1 and clean.lower() == clean.lower()[::-1]:
        palindrome.append(clean)

print("Palindrome Words:", palindrome)

# Reverse words
reverse_words = [word[::-1] for word in words]
print("Reversed Words:", reverse_words)

# Mask email or phone
email = re.search(r'[\w.-]+@[\w.-]+', text)
phone = re.search(r'\b\d{10}\b', text)

if email:
    address = email.group()
    masked = address[:2] + "***" + address[address.index("@"):]
    print("Masked Email:", masked)

if phone:
    number = phone.group()
    print("Masked Phone:", "******" + number[-4:])

# Password security rules
rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    " " not in password
]

score = sum(rules)

print("\n--- PASSWORD REPORT ---")

print("Length >= 10:", rules[0])
print("Mixed Case:", rules[1])
print("Contains Digit:", rules[2])
print("Contains Symbol:", rules[3])
print("No Spaces:", rules[4])

print("Password Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
