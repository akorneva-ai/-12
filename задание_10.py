def maxlist(a):
    """
    Find the maximum element in a list
    :param a: List of integer values
    :return: Maximum element of the list
    """
    if len(a) == 1:
        return a[0]

    max_rest = maxlist(a[1:])

    if a[0] > max_rest:
        return a[0]
    return max_rest

