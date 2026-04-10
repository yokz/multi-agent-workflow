def fibonacci(n):
    """Return a list of the first n Fibonacci numbers.

    Args:
        n: Number of terms to return. Must be a non-negative integer.

    Returns:
        A list of the first n Fibonacci numbers.

    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is a negative integer.
    """
    if not isinstance(n, int):
        raise TypeError(f"n must be an integer, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n must be a non-negative integer, got {n}")

    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result
