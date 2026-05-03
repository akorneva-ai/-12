def degree5(n):
    """
    Determine which power of 5 a natural number is
    :param n: Natural number
    :return: Power of 5 if n is a power of 5, otherwise -1
    """
    if n == 1:
        return 0
    if n % 5 != 0:  #проверяем текущее число
        return -1

    result = degree5(n // 5)

    if result == -1:
        return -1 #проверяем результат рекурсии
    return degree5(n // 5) + 1

