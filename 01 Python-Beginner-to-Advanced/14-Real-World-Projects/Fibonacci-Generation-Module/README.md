
# Core Algorithmic Fibonacci Generation Module

## Overview
A Python module that generates Fibonacci sequences using an iterative algorithm and measures its average execution time.

## Features
- Generates Fibonacci sequences.
- Uses an iterative approach.
- Validates user input.
- Handles negative and invalid inputs.
- Measures execution time using Python's timeit module.

## Technologies
- Python 3
- timeit (Python standard library)

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

## Example Output

```text
Enter the number of Fibonacci terms: 10

Fibonacci sequence: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

Average execution time: 0.00000XXX seconds
```

## Algorithm

The program uses an iterative approach:
- Start with a = 0 and b = 1.
- Append a to the result.
- Update a and b to the next two Fibonacci numbers.
- Repeat until n terms are generated.

## Time and Space Complexity

- Time Complexity: O(n)
- Space Complexity: O(n)

## Author
Maryam-devloper
