def fibonacci(n):
    """Function to return the Fibonacci sequence up to n."""
    sequence = []
    a, b = 0, 1
    while a < n:
        sequence.append(a)
        a, b = b, a + b
    return sequence

# Example usage
if __name__ == "__main__":
    n = 100  # Change this value to get more or fewer Fibonacci numbers
    print(f"The Fibonacci sequence up to {n} is: {fibonacci(n)}")
