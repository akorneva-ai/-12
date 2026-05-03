def pownum(a,n):
    """
    Calculate the n-th power of a real number
    :param a: Base number
    :param n: Natural exponent
    :return: The value of a raised to the power of n
    """
    if n == 0:
        return 1
    return a*pownum(a,n-1)

