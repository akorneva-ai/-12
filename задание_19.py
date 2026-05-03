def count(a, b):
    """
    Count the number of largest squares that can be cut from a rectangle
    :param a: First side of the rectangle
    :param b: Second side of the rectangle
    :return: Number of squares
    """
    if a == b:
        return 1

    if a > b:
        return 1 + count(a - b, b)
    return 1 + count(a, b - a)

