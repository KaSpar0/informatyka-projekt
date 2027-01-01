from zipimport import cp437_table

from matplotlib import pyplot as plt
import numpy as np
from matplotlib.axes import Axes
import configparser
import re
config = configparser.ConfigParser()
config.read("config.ini")

def get_coefficient(function: str):
    pattern = r"\((.*?)x\)"
    coefficient = re.search(pattern, function).group(1)
    if coefficient == None:
        raise Exception("Niepoprawny format danych wejsciowych")
    elif coefficient == "":
        return 1.0
    else:
        return float(coefficient)

def trigonometric_function(formula: str, ax: Axes):
    formula_els = formula.split(" ")
    x = np.linspace(float(config["DEFAULT"]["XLowerBound"]), float(config["DEFAULT"]["XUpperBound"]), int(config["DEFAULT"]["SamplesNum"]))
    graph = 0
    plus_or_minus = 1
    for element in formula_els:
        if(element[0:3] == "sin"):
            coefficient = get_coefficient(element)
            graph += plus_or_minus * np.sin(coefficient * x)
        elif(element[0:3] == "cos"):
            coefficient = get_coefficient(element)
            graph += plus_or_minus * np.cos(coefficient * x)
        elif(element[0:3] == "tan"):
            coefficient = get_coefficient(element)
            graph += plus_or_minus * np.tan(coefficient * x)
        elif(element == "+"):
            plus_or_minus = 1
        elif(element == "-"):
            plus_or_minus = -1
        else:
            raise Exception("Niepoprawny format danych wejsciowych")
    ax.plot(x, graph, label=formula)
    ax.legend()
    plt.show()
