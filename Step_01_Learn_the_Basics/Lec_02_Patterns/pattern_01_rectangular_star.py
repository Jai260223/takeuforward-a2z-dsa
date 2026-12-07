"""
Pattern 1: Rectangular Star Pattern
Example (n = 4):
* * * *
* * * *
* * * *
* * * *
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, n):
            print("*", end=" ")
        print()

if __name__ == "__main__":
    print_pattern(4)
