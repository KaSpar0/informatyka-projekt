from matplotlib import pyplot as plt
import numpy as np
from polynomial_function import polynomial_function
from trigonometric_functions import trigonometric_function
from menu import menu

user_input = menu()
fig, ax = plt.subplots()
while(user_input):
    if user_input == 1:
        print("Podaj ponizej czynniki wielomianu: ")
        coefficients = input()
        try:
            coefficients = coefficients.split(" ")
            for i in range(len(coefficients)):
                coefficients[i] = float(coefficients[i])
            polynomial_function(coefficients, ax)
        except:
             print("Podane dane nie zgadzaja sie z formatem")
    elif user_input == 2:
        print("Podaj wzor funkcji")
        formula = input()
        try:
            trigonometric_function(formula, ax)
        except(Exception):
            print(Exception.args[0])
    user_input = menu()
