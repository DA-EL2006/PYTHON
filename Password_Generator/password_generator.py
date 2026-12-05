#------------------------------------
#      AUTHOR: KAYODE DAVID ODUNAYO
#------------------------------------
import string
import secrets
import random

#FUNCTION 
def password(length=12):

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    special_characters = string.punctuation

    all_characters = lowercase + uppercase + numbers + special_characters

    #METHOD 1: using secrets module to generate a secure password
    # password = "".join(secrets.choice(all_characters) for i in range(length))

    #METHOD 2: using random module to generate a password
    password = "".join(random.choice(all_characters) for i in range(length))
    return password

print(password(12))