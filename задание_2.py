def count(n):
    """
     Count the number of digits in a natural number
    :param n: Natural number
    :return: Number of digits in n
    """
    if n // 10 == 0:
        return 1
    return 1 + count(n // 10)

