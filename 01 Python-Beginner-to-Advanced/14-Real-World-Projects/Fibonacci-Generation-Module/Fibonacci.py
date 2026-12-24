
import timeit


def fibonacci(n):
    """Generate the first n Fibonacci numbers."""

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input must be an integer.")

    if n < 0:
        raise ValueError("Input cannot be negative.")

    result = []
    a, b = 0, 1

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result


def benchmark(n, repeats=1000):
    """Calculate the average execution time."""

    execution_time = timeit.timeit(
        lambda: fibonacci(n),
        number=repeats
    )

    return execution_time / repeats


# Main program
if __name__ == "__main__":
    try:
        number = int(input("Enter the number of Fibonacci terms: "))

        sequence = fibonacci(number)
        print("Fibonacci sequence:", sequence)

        average_time = benchmark(number)

        print(f"Average execution time: {average_time:.8f} seconds")

    except (ValueError, TypeError) as error:
        print("Invalid input:", error)
