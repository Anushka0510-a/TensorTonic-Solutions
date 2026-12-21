import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    z = np.transpose(X)

    m1 = np.dot(z, X)

    m2 = np.dot(z, y)

    m3 = np.linalg.det(m1)
    m4 = np.linalg.inv(m1)

    w = np.dot(m4, m2)

    return w