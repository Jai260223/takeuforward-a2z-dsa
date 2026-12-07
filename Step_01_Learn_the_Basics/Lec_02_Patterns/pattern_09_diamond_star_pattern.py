"""
Pattern 9: Diamond Star Pattern
Example (n = 5):
    *    
   ***   
  *****  
 ******* 
*********
*********
 ******* 
  *****  
   ***   
    *    
"""

def print_pattern(n: int) -> None:
    # Top half
    for i in range(0, n):
        for j in range(0, n - i - 1):
            print(" ", end="")
        for j in range(0, 2 * i + 1):
            print("*", end="")
        for j in range(0, n - i - 1):
            print(" ", end="")
        print()

    # Bottom half
    for i in range(0, n):
        for j in range(0, i):
            print(" ", end="")
        for j in range(0, 2 * n - 2 * i - 1):
            print("*", end="")
        for j in range(0, i):
            print(" ", end="")
        print()

if __name__ == "__main__":
    print_pattern(5)
