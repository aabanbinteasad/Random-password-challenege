import random
import string

def generate_password(length=12):

    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits

    all_chars = upper + lower + digits

    password = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits)
    ]

    password += random.choices(all_chars, k=length - 3)

    random.shuffle(password)

    return ''.join(password)

print("Your random password is:", generate_password(12))
