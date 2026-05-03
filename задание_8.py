def fib(k):
    """
    Calculate the k-th Fibonacci number
    :param k: Number of the Fibonacci element
    :return: The k-th Fibonacci number
    """
    if k < 3:
        return 1
    return fib(k - 1) + fib(k - 2)

