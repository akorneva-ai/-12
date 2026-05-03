def ten_to_n(x, n):
    """
    Convert a natural number from decimal to an n-based numeral system
    :param x: Natural number in decimal system
    :param n: Base of the target numeral system (from 2 to 16)
    :return: String representation of the number in base n
    """
    digits = "0123456789ABCDEF"

    if x == 0:
        return "0"


    def convert(x):
        """
        Recursively build the representation of a number in base n
        :param x: Current value to convert
        :return: Partial string representation of the number in base n
        """
        if x == 0:
            return ""
        return convert(x // n) + digits[x % n]

    return convert(x)

