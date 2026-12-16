#implementing horner's algorithm 

def horner(coefficients, x):
    n = len(coefficients) - 1
    result = coefficients[n]

    for i in range (n-1, -1, -1):
        result = result * x + coefficients[i]

    return result




