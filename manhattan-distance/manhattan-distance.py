import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    x = np.asarray(x, dtype = float)
    y = np.asarray(y, dtype = float)

    sum = 0

    for i in range(len(x)):
        sum = sum + abs(x[i] - y[i])

    return sum 