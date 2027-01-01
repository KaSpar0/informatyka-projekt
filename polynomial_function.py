from matplotlib import pyplot as plt
import numpy as np
from matplotlib.axes import Axes
import configparser
config = configparser.ConfigParser()
config.read("config.ini")

def polynomial_function(coefficients: list, ax: Axes):
    x = np.linspace(float(config["DEFAULT"]["XLowerBound"]), float(config["DEFAULT"]["XUpperBound"]), int(config["DEFAULT"]["SamplesNum"]))
    graph = 0
    label = ""
    for i in range(len(coefficients)):
        if coefficients[i] == 0:
            continue
        graph += coefficients[i] * x ** (len(coefficients) - i - 1)
        if i == len(coefficients)-1:
            label += f'{coefficients[i]}'
        else:
            if i == len(coefficients) - 2:
                label += f'{coefficients[i]}x '
            else:
                label += f'{coefficients[i]}x^{len(coefficients) - i - 1} '
            if coefficients[i + 1] > 0:
                label += "+ "
    ax.plot(x, graph, label=label)
    ax.legend()
    plt.show()
