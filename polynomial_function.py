from matplotlib import pyplot as plt
import numpy as np
from matplotlib.axes import Axes


def polynomial_function(factors: list, ax: Axes):
    x = np.linspace(-10, 10, 100)
    graph = 0
    label = ''
    for i in range(len(factors)):
        if factors[i] == 0:
            continue
        graph += factors[i] * x**(len(factors)-i-1)
        if i == len(factors)-1:
            label += f'{factors[i]}'
        else:
            if i == len(factors) - 2:
                label += f'{factors[i]}x '
            else:
                label += f'{factors[i]}x^{len(factors)-i-1} '
            if factors[i+1] > 0:
                label += "+ "

    ax.plot(x, graph, label=label)
    ax.legend()
    plt.show()
