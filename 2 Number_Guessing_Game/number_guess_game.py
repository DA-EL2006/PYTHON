#--------------------------------
# AUTHOR = KAYODE DAVID ODUNAYO
#--------------------------------

import random


while True:
    guess = input("Guess a number: ")

    true_number = random.randint(1, 100)

    if int(guess) == true_number:
        print("You got the number correctly!", true_number)
    else:
        print("Guess again. The right number is ", true_number)