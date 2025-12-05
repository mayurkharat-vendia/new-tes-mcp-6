def add(a, b):
    """
    Add two numbers together.
    
    Parameters:
        a (int or float): First number
        b (int or float): Second number
    
    Returns:
        int or float: Sum of a and b
    """
    return a + b


def main():
    """Demonstrate the add function with examples."""
    # Test with integers
    print("Integer addition:")
    print(f"add(10, 5) = {add(10, 5)}")
    print(f"add(100, 250) = {add(100, 250)}")
    
    # Test with floats
    print("\nFloat addition:")
    print(f"add(3.14, 2.86) = {add(3.14, 2.86)}")
    print(f"add(0.1, 0.2) = {add(0.1, 0.2)}")
    
    # Test with negative numbers
    print("\nNegative number addition:")
    print(f"add(-5, 3) = {add(-5, 3)}")
    print(f"add(-10, -20) = {add(-10, -20)}")


if __name__ == "__main__":
    main()