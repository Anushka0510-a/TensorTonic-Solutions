import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """

    x = np.asarray(x, dtype = float)
    y = np.asarray(y, dtype= float)

    sum = 0

    for i in range(len(x)):
        sum = sum + (x[i] - y[i])**2

    result = sum ** 0.5

    return result 
        