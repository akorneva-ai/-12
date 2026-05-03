def combin(n, k):
    """
    Calculate the number of combinations of k elements from n elements
    :param n: Total number of elements
    :param k: Number of selected elements
    :return: Number of combinations
    """
    if n == k:
        return 1
    return n * combin(n - 1, n - k) // k

