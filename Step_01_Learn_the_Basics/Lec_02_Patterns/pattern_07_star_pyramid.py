"""
Pattern 7: Star Pyramid
Example (n = 5):
    *    
   ***   
  *****  
 ******* 
*********
"""

def print_pattern(n: int) -> None:
    for i in range(0, n):
        for j in range(0, n - i - 1):
            print(" ", end="")
        for j in range(0, 2 * i + 1):
            print("*", end="")
        for j in range(0, n - i - 1):
            print(" ", end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
