"""
Pattern 22: The Number Pattern (Concentric Number Square)
Example (n = 5):
5 5 5 5 5 5 5 5 5
5 4 4 4 4 4 4 4 5
5 4 3 3 3 3 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 2 1 2 3 4 5
5 4 3 2 2 2 3 4 5
5 4 3 3 3 3 3 4 5
5 4 4 4 4 4 4 4 5
5 5 5 5 5 5 5 5 5
"""

def print_pattern(n: int) -> None:
    size = 2 * n - 1
    for i in range(0, size):
        for j in range(0, size):
            top = i
            left = j
            bottom = (size - 1) - i
            right = (size - 1) - j
            val = n - min(top, left, bottom, right)
            print(val, end=" ")
        print()

if __name__ == "__main__":
    print_pattern(5)
