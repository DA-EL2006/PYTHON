#----------------------------------
# AUTHOR : KAYODE DAVID ODUNAYO
#----------------------------------

with open("words.txt", "r") as file:
    words = file.read().split()
    print(words)
    print(len(words))

