def  nod(a,b):
    """
    Calculate the greatest common divisor of two natural numbers
    :param a: First natural number
    :param b: Second natural number
    :return: Greatest common divisor of a and b
    """
    if b == 0:
        return a
    return nod(a, a % b)

