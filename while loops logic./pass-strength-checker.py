```python
import string


def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Weak Password"

    elif score <= 4:
        return "Medium Password"

    else:
        return "Strong Password"


print("=" * 35)
print("       PASSWORD STRENGTH CHECKER")
print("=" * 35)

password = input("\nEnter your password: ")

result = check_password(password)

print(f"\nPassword Strength: {result}")
print("=" * 35)
```