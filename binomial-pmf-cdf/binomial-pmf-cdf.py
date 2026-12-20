import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    x = math.factorial(n)/(math.factorial(k) * math.factorial(n-k))

    pmf = x * (p**k) *((1-p)**(n-k))

    cmf = 0
    for i in range(0, k+1):
        y = math.factorial(n) / (math.factorial(i) * math.factorial(n-i))
        cmf = cmf + (y* (p**i) * ((1-p)**(n-i)))

    dict = {"pmf": pmf, "cdf": cmf}
    return dict