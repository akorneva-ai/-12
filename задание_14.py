def numbers(x):
    """
    Print the digits of a natural number in reverse order
    :param x: Natural number
    :return: None
    """
    if x == 0:
        return
    print(x % 10)
    numbers(x // 10)

