# Step 1: Basic Maths (Python)

**Author:** Jaiganapathi SB  
**Module:** Striver's A2Z DSA Sheet — Basic Maths  
**Language:** Python 3  

This directory contains clean, well-documented Python solutions and individual walkthroughs for all **13 Basic Maths** problems from Striver's A2Z DSA Course.

---

## Problems & Solutions

| # | Problem | Difficulty | Folder & Write-up | Code | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | Count all Digits of a Number | Basic | [README](./01_Count_All_Digits/README.md) | [solution.py](./01_Count_All_Digits/solution.py) | $O(\log_{10} n)$ | $O(\log_{10} n)$ |
| 02 | Count Number of Odd Digits in a Number | Basic | [README](./02_Count_Odd_Digits/README.md) | [solution.py](./02_Count_Odd_Digits/solution.py) | $O(\log_{10} n)$ | $O(\log_{10} n)$ |
| 03 | Reverse a Number | Core | [README](./03_Reverse_A_Number/README.md) | [solution.py](./03_Reverse_A_Number/solution.py) | $O(\log_{10} n)$ | $O(1)$ |
| 04 | Palindrome Number | Basic | [README](./04_Palindrome_Number/README.md) | [solution.py](./04_Palindrome_Number/solution.py) | $O(\log_{10} n)$ | $O(1)$ |
| 05 | Return the Largest Digit in a Number | Basic | [README](./05_Largest_Digit_In_Number/README.md) | [solution.py](./05_Largest_Digit_In_Number/solution.py) | $O(\log_{10} n)$ | $O(\log_{10} n)$ |
| 06 | Factorial of a Given Number | Basic | [README](./06_Factorial_Of_A_Number/README.md) | [solution.py](./06_Factorial_Of_A_Number/solution.py) | $O(n)$ | $O(n)$ |
| 07 | Check if the Number is Armstrong | Basic | [README](./07_Armstrong_Number/README.md) | [solution.py](./07_Armstrong_Number/solution.py) | $O(\log_{10} n)$ | $O(\log_{10} n)$ |
| 08 | Check for Perfect Number | Basic | [README](./08_Perfect_Number/README.md) | [solution.py](./08_Perfect_Number/solution.py) | $O(n)$ | $O(\sqrt{n})$ |
| 09 | Check for Prime Number | Core | [README](./09_Prime_Number/README.md) | [solution.py](./09_Prime_Number/solution.py) | $O(n)$ | $O(\sqrt{n})$ |
| 10 | Count of Prime Numbers till N | Basic | [README](./10_Count_Primes_Till_N/README.md) | [solution.py](./10_Count_Primes_Till_N/solution.py) | $O(n^2)$ | $O(\sqrt{n})$ |
| 11 | GCD of Two Numbers | Core | [README](./11_GCD_Of_Two_Numbers/README.md) | [solution.py](./11_GCD_Of_Two_Numbers/solution.py) | $O(\log(\min(n_1, n_2)))$ | $O(1)$ |
| 12 | LCM of Two Numbers | Core | [README](./12_LCM_Of_Two_Numbers/README.md) | [solution.py](./12_LCM_Of_Two_Numbers/solution.py) | $O(\log(\min(n_1, n_2)))$ | $O(1)$ |
| 13 | Divisors of a Number | Core | [README](./13_Divisors_Of_A_Number/README.md) | [solution.py](./13_Divisors_Of_A_Number/solution.py) | $O(n)$ | $O(\sqrt{n})$ |

---

## Key Concepts Covered
* **Digit Extraction & Manipulation:** Using modulo (`% 10`), integer division (`// 10`), and string/list comprehension techniques to count, reverse, and inspect digits.
* **Number Properties:** Checking palindromes, Armstrong numbers, and perfect numbers using divisor summation and power accumulation.
* **Divisors & Primality:** Enumerating positive divisors and identifying prime numbers by verifying a divisor count of `2`.
* **Euclidean Algorithm:** Computing $\text{GCD}(n_1, n_2)$ in logarithmic time and deriving $\text{LCM}(n_1, n_2) = \frac{n_1 \times n_2}{\text{GCD}(n_1, n_2)}$.