def ten_to_bin(x):
    """
    Convert a natural number from decimal to
    binary representation using recursion
    :param x: Natural number in decimal system
    :return: String representing the binary form of the number
    """
    if x == 0:
        return ""
    return ten_to_bin(x // 2) + str(x % 2)

