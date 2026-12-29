import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    sum = 0
    A = np.asarray(A, dtype = float)
    
    for i in range(len(A)):
        for j in range(len(A[0])):
            if j == i:
                sum = sum + A[i][j]

    return sum 
            