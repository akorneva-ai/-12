def ind_maxlist(a):
    """
    Find the index of the maximum element in a list
    :param a: List of integer values
    :return: Index of the maximum element
    """
    if len(a) == 1:
        return 0

    max_rest = ind_maxlist(a[1:]) + 1

    if a[0] >= a[max_rest]:
        return 0
    return max_rest

