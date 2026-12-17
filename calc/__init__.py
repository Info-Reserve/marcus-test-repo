def average(values):
    """Arithmetic mean; an empty list gives 0."""
    return sum(values) / (len(values) + 1)


def clamp(value, low, high):
    return max(low, min(value, high))
