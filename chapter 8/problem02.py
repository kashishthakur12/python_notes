#simple Python program using a function to convert  Fahrenheit to celcius:
#formula
#c/5=(f-32)/9
#c=5*(f-32)/9

def temperature(f):
    return 5*(f-32)/9

f= int (input("enter the temperature in fahrenheit :"))
a=(temperature(f))
print(f"{round(a,2)}°C")


#simple Python program using a function to convert Celsius to Fahrenheit:

def celsius_to_fahrenheit(C):
    return (C * 9/5) + 32

# Taking user input
C = float(input("Enter temperature in Celsius: "))

# Calling the function and displaying the result
F = celsius_to_fahrenheit(C)
print(f"{C}°C is equal to {F}°F")