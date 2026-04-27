import random
import string

all_characters = string.ascii_lowercase + \
                 string.ascii_uppercase + \
                 string.digits + \
                 string.punctuation

password = ""

for _ in range(12):
    random_char = random.choice(all_characters)
    password = password + random_char

print("Your 12-character password:", password) 