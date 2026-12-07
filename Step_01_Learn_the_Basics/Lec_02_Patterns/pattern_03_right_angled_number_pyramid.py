"""
Pattern 3: Right-Angled Number Pyramid
Example (n = 5):
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, i + 1):
            print(j + 1, end=" ")
        print()

if __name__ == "__main__":
    print_pattern(5)
