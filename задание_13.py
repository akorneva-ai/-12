def odd_list(a, n):
    """
    Return a list of even numbers from the first n elements of a list
    :param a: List of integer values
    :param n: Number of elements to process
    :return: List of even values
    """
    if n == 0:
        return []

    rest = odd_list(a, n - 1)

    if a[n - 1] % 2 == 0:
        return rest + [a[n - 1]]
    return rest

