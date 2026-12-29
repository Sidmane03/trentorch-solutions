def count_doubling_steps(n: int) -> int:
    """
    n: int

    Returns int: how many times the loop body runs.
    """
    return (n - 1).bit_length()
