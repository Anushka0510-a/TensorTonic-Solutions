import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.asarray(A, dtype = float)
    rows = len(A)
    cols = len(A[0])

    result = [[0.0] * rows for i in range(cols)]

    for i in range(rows):
        for j in range(cols):
            result[j][i] = A[i][j]

    return result