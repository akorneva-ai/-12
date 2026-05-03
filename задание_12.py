def search(a, x):
    """
    Check whether a given value exists in a list
    :param a: List of integer values
    :param x: Value to search for
    :return: 1 if the value is found, otherwise 0
    """
    if len(a) == 0:
        return 0
    if a[0] == x:
        return 1
    return search(a[1:], x)

