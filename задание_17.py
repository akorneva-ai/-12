def function1(x):
    """
    Determine whether a natural number is prime using a recursive algorithm
    :param x: Natural number
    :return: 1 if the number is prime, otherwise 0
    """
    if x <= 1:
        return 0


    def check(divider):
        """
        Recursively check whether x has a divisor starting from 2
        :param divider: Current divisor being tested
        :return: 1 if no divisors are found, otherwise 0
        """
        if divider == x:
            return 1
        if x % divider == 0:
            return 0
        return check(divider + 1)

    return check(2)

