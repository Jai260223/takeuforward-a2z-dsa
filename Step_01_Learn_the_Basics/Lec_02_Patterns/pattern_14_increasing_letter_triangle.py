"""
Pattern 14: Increasing Letter Triangle Pattern
Example (n = 5):
A
AB
ABC
ABCD
ABCDE
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, i + 1):
            print(chr(65 + j), end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
