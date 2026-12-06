#---------------------------------------
# AUTHOR = KAYODE DAVID ODUNAYO
#---------------------------------------

#Accepts the intended temperature value
temperature = input("Enter temperature: ")

#Accepts the unit of the input temperature value
unit = input("Enter the unit (Celsius or Fahrenheit) : ")

if unit == "Celsius":
    #Converts the temperature to Fahrenheit
    converter = 9/5 * (int(temperature) - 32)
else:
    #Converts the temperature to Celsius
    converter = 5/9 * (int(temperature) + 32)

print(converter)