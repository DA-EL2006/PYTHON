#------------------------------
#  AUTHOR: KAYODE DAVID ODUNAYO
#------------------------------

import math
num = []
op = []

while True:
    num_input = input("Put the number you want to calculate here :")
    num.append(float(num_input))
    
    op_input = input("Which operator do you want to use out of (+, -, /, *) and =  for ending it: ")
    
    if op_input == "=":
        
        equation = ""
        
        for i in range(len(op)):
            equation += str(num[i]) + "" + str(op[i]) + "" 
        equation += str(num[-1])
        print(equation)

        for i in range(len(op)):
            if op[i] == "+":
                result = float(num[i] + num[i+1])
            elif op[i] == "-":
                result = float(num[i] - num[i+1])
            elif op[i] == "/":
                result = float(num[i] / num[i+1])
            elif op[i] == "*":
                result = float(num[i] * num[i+1])
            else:
                print("Invalid operator used")
        print(float(result))
        break
        
    else:
        op.append(op_input)
        continue 









