def sum_progress(a1, r, n):
    """
    Calculate the sum of the first n terms of an arithmetic progression
    :param a1: First term of the arithmetic progression
    :param r: Common difference of the arithmetic progression
    :param n: Number of terms
    :return: Sum of the first n terms
    """
    if n == 1:
        return a1
    return sum_progress(a1, r, n - 1) + (a1 + r * (n - 1))

