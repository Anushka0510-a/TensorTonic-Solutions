import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    X = np.asarray(X, dtype = float)
    rows = len(X)
    cols = len(X[0])

    mean = []

    for j in range(cols):
        total = 0
        for i in X:
            total = total + i[j]

        mean.append(total/rows)

    cov = []
    for j in range(cols):
        cov_row = []
        for i in range(cols):
            total = 0
            for k in X:
                total = total + (k[j] - mean[j]) * (k[i] - mean[i])
            cov_row.append(total/(rows-1))
        cov.append(cov_row)

    stan_d = []

    for i in range(cols):
        sum = 0
        for j in X:
            sum = sum + (j[i] - mean[i]) ** 2
        sd = (sum/(rows-1)) ** 0.5
        stan_d.append(sd)

    for i in range(cols):
        for j in range(cols):
            cov[i][j] = cov[i][j] / (stan_d[i] * stan_d[j])

    return cov
            
            