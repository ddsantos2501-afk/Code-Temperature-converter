# Code Temperature Converter
# Aurthor: Darwin

# Ask what shape pool do you have?

print ("Hi my Name is Darwin")
sTempType = input("Is The temp F for Fahrenheit or C for Celsius:")

if sTempType == "F":
    sTempType = float(input("The temperature is -30 Fahrenheit"))

elif sTempType == "C":
    sTempType = float(input("The Temperature is 90 Celsius"))

else:
    print("Must enter F or C")
    
