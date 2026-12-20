print("===== TEXT FORENSICS & PASSWORD AUDITOR =====")

# Input paragraph
text = input("Enter a multi-word paragraph: ")

# Input password
password = input("Enter candidate password: ")

# Word and sentence count
words = text.split()
sentences = text.split(".")

print("\n===== TEXT REPORT =====")

print("Total Words:", len(words))
print("Total Sentences:", len([s for s in sentences if s.strip()]))

# Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in text:

    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
print("\n===== PALINDROME WORDS =====")

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed words
print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

print()

# Masked preview
print("\n===== MASKED PREVIEW =====")

masked = ""

for word in words:

    if "@" in word:
        parts = word.split("@")

        if len(parts) == 2:
            masked += parts[0][:2] + "***@" + parts[1] + " "

    elif word.isdigit() and len(word) >= 8:
        masked += word[:2] + "*" * (len(word) - 4) + word[-2:] + " "

    else:
        masked += word + " "

print(masked)

# Password validation
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

# Rule 1: Length
if len(password) >= 10:
    print("1. Length >= 10: Passed")
    score += 1
else:
    print("1. Length >= 10: Failed")

# Rule 2: Mixed case
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    print("2. Mixed Case: Passed")
    score += 1
else:
    print("2. Mixed Case: Failed")

# Rule 3: Digit
if any(c.isdigit() for c in password):
    print("3. Contains Digit: Passed")
    score += 1
else:
    print("3. Contains Digit: Failed")

# Rule 4: Special Symbol
if any(not c.isalnum() and not c.isspace() for c in password):
    print("4. Special Symbol: Passed")
    score += 1
else:
    print("4. Special Symbol: Failed")

# Rule 5: No Spaces
if not any(c.isspace() for c in password):
    print("5. No Spaces: Passed")
    score += 1
else:
    print("5. No Spaces: Failed")

print("\nPassword Strength Score:", score, "/ 5")

if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")

print("\n===== PROGRAM COMPLETED =====")