"""
Pattern 17: Alpha-Hill Pattern
Example (n = 5):
    A    
   ABA   
  ABCBA  
 ABCDCBA 
ABCDEDCBA
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, n - i - 1):
            print(" ", end="")
        ch = 65
        for j in range(0, 2 * i + 1):
            print(chr(ch), end="")
            if j < i:
                ch += 1
            else:
                ch -= 1
        for j in range(0, n - i - 1):
            print(" ", end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
