from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = np.asarray(x, dtype = float)
    sum = 0

    hash = {}
    for num in x:
        sum = sum + num
        if num in hash:
            hash[num] = hash[num] + 1
        else:
            hash[num] = 1

        mode = max(hash, key= hash.get)
    mean = sum /len(x)

    x = np.sort(x)

    if (len(x)%2)==0:
        median = (x[len(x)//2-1] + x[len(x)//2])/2
    else:
        median = x[len(x)//2]

    dict = {
        'mean': mean,
        'median': median,
        'mode' : mode
    }

    return dict
    

    