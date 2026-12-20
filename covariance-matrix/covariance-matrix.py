import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    n_sample = len(X)
    n_features = len(X[0])

    means = []

    for j in range(n_features):
        total = 0.0
        for row in X:
            total = total + row[j]
        means.append(total/n_sample)
    covariance = []

    for i in range(n_features):
        covariance_row = []
        for j in range(n_features):
            total = 0.0
            for row in X:
                total += (row[i]- means[i]) * (row[j] - means[j])
            covariance_row.append(total/(n_sample - 1))

        covariance.append(covariance_row)

    return np.array(covariance)