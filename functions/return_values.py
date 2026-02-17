# Example 3: Returning multiple values

def get_min_max(numbers):
    """Return minimum and maximum from a list."""
    return min(numbers), max(numbers)

nums = [4, 7, 1, 9, 3]
minimum, maximum = get_min_max(nums)
print("Min:", minimum, "Max:", maximum)

