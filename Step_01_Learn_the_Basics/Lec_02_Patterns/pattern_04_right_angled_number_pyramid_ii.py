"""
Pattern 4: Right-Angled Number Pyramid - II
Example (n = 5):
1
22
333
4444
55555
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, i + 1):
            print(i + 1, end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
