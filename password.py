import random
import string
characters = string.ascii_letters + string.digits + string.punctuation
length =int(input("Enter the length of the password: "))

password = "".join(random.choice(characters) for i in range(length))

print("Strong password:", password)