"""
Pattern 11: Binary Number Triangle Pattern
Example (n = 5):
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        start = 1 if i % 2 == 0 else 0
        for j in range(0, i + 1):
            print(start, end=" ")
            start = 1 - start
        print()

if __name__ == "__main__":
    print_pattern(5)
