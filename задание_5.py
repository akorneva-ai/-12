def mod_number(a,b):
    """
    Calculate the remainder of dividing one natural number by another
    :param a: Dividend
    :param b: Divisor
    :return: Remainder of division of a by b
    """
    if a < b:
        return a
    return mod_number(a - b,b)

