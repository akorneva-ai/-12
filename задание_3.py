def progress(a1, r, n):
    """
    Calculate the n-th term of an arithmetic progression
    :param a1: First term of the arithmetic progression
    :param r: Common difference of the arithmetic progression
    :param n: Number of the term
    :return: The n-th term of the arithmetic progression
    """
    if n == 1:
        return a1
    return progress(a1, r, n - 1) + r

