import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    x = np.asarray(x, dtype= float)

    result = []

    mean = p

    v = p* float(1-p)

    for num in x:
        if num == 1:
            result.append(p)
        else:
            result.append(1-p)

    return {"pmf": result, "mean": mean, "variance":float(v) }

            