"""
Pattern 10: Half Diamond Star Pattern
Example (n = 5):
*
**
***
****
*****
****
***
**
*
"""

def print_pattern(n: int) -> None:
    for i in range(0, 2 * n - 1):
        stars = i + 1 if i < n else 2 * n - i - 1
        for j in range(0, stars):
            print("*", end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
