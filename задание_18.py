def simmetr(s, i, j):
    """
    Check whether a part of a string is symmetric
    :param s: Input string
    :param i: Start index of the checked part
    :param j: End index of the checked part
    :return: True if the part is symmetric, otherwise False
    """
    if i >= j:
        return True

    if s[i] != s[j]:
        return False

    return simmetr(s, i + 1, j - 1)

