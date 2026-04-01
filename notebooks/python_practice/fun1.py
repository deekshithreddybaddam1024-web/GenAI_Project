# Simple function with two parameters

def add_numbers(a, b):
    """
    A simple function that takes two parameters and returns their sum.
    
    Parameters:
    a (int/float): First number
    b (int/float): Second number
    
    Returns:
    int/float: Sum of a and b
    """
    return a + b


# Example usage
result = add_numbers(5, 10)
print(f"Result: {result}")  # Output: Result: 15

result2 = add_numbers(3.5, 2.5)
print(f"Result: {result2}")  # Output: Result: 6.0
