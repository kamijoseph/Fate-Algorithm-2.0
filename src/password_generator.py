
# password generator
import string
import random

def password_generator(length: int) -> str:
    if length < 8:
        raise ValueError("password must be atleast 8 characters")
    
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special_characters = string.punctuation
    
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_characters)
    ]

    all_chars = uppercase + lowercase + digits + special_characters
    password += random.choices(all_chars, k = length - 8)
    random.shuffle(password)
    
    return ''.join(password)

def main():
    pass

if __name__ == "__name__":
    main()