from matplotlib import pyplot as plt
import numpy as np
from polynomial_function import polynomial_function
from menu import menu
user_input = menu()

fig, ax = plt.subplots(1, 1)
while user_input:
    if user_input == 1:
        print("Podaj ponizej czynniki wielomianu: ")
        factors = input()
        try:
            factors = factors.split(" ")
            for i in range(len(factors)):
                factors[i] = float(factors[i])
            polynomial_function(factors, ax)
        except:
            print("Podane dane nie zgadzaja sie z formatem")
    user_input = menu()
