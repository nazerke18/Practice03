# Example 2: Default arguments and positional arguments

def power(base, exponent=2):
    """Return base raised to exponent (default is 2)."""
    return base ** exponent

print(power(5))      # 5^2
print(power(2, 3))   # 2^3

