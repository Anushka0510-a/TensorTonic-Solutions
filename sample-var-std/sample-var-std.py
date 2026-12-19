import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype = float)
    y = 1/(len(x)-1)

    sum = 0

    for num in x:
        sum = sum + (num - np.mean(x)) ** 2

    variance = y * sum 

    stand_dev = variance ** 0.5

    return {"variance": variance , "standard_deviation": stand_dev}