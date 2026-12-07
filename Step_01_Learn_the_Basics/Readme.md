# Step 1: Learn the Basics — Lecture 2: Build-up Logical Thinking (Patterns)

Python implementations for pattern-printing problems from **Striver's A2Z DSA Course / Sheet**, solved using a structured 0-based nested loop approach.

---

## Core Framework (The 3 Rules)

Every pattern in this folder is derived using three systematic steps:
1. **Outer Loop (`i`):** Count the total number of rows (`n`) and run `for i in range(0, n):`.
2. **Inner Loop (`j`):** Connect the number of columns in each row directly to the row index `i` (using linear step equations such as `i + 1`, `n - i`, or `2 * i + 1`).
3. **Print Logic:** Print the required character (`*`, digits, or ASCII letters via `chr()`), then call `print()` to move to the next line.

---

## Solved Patterns

| # | Pattern Name | File | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :---: | :---: |
| 01 | Rectangular Star Pattern | [`pattern_01_rectangular_star.py`](./pattern_01_rectangular_star.py) | $O(N^2)$ | $O(1)$ |
| 02 | Right-Angled Triangle Pattern | [`pattern_02_right_angled_triangle.py`](./pattern_02_right_angled_triangle.py) | $O(N^2)$ | $O(1)$ |
| 03 | Right-Angled Number Pyramid | [`pattern_03_right_angled_number_pyramid.py`](./pattern_03_right_angled_number_pyramid.py) | $O(N^2)$ | $O(1)$ |
| 04 | Right-Angled Number Pyramid - II | [`pattern_04_right_angled_number_pyramid_ii.py`](./pattern_04_right_angled_number_pyramid_ii.py) | $O(N^2)$ | $O(1)$ |
| 05 | Inverted Right Pyramid | [`pattern_05_inverted_right_pyramid.py`](./pattern_05_inverted_right_pyramid.py) | $O(N^2)$ | $O(1)$ |
| 07 | Star Pyramid | [`pattern_07_star_pyramid.py`](./pattern_07_star_pyramid.py) | $O(N^2)$ | $O(1)$ |
| 08 | Inverted Star Pyramid | [`pattern_08_inverted_star_pyramid.py`](./pattern_08_inverted_star_pyramid.py) | $O(N^2)$ | $O(1)$ |
| 09 | Diamond Star Pattern | [`pattern_09_diamond_star_pattern.py`](./pattern_09_diamond_star_pattern.py) | $O(N^2)$ | $O(1)$ |
| 10 | Half Diamond Star Pattern | [`pattern_10_half_diamond_star_pattern.py`](./pattern_10_half_diamond_star_pattern.py) | $O(N^2)$ | $O(1)$ |
| 11 | Binary Number Triangle Pattern | [`pattern_11_binary_number_triangle.py`](./pattern_11_binary_number_triangle.py) | $O(N^2)$ | $O(1)$ |
| 14 | Increasing Letter Triangle Pattern | [`pattern_14_increasing_letter_triangle.py`](./pattern_14_increasing_letter_triangle.py) | $O(N^2)$ | $O(1)$ |
| 17 | Alpha-Hill Pattern | [`pattern_17_alpha_hill_pattern.py`](./pattern_17_alpha_hill_pattern.py) | $O(N^2)$ | $O(1)$ |
| 22 | The Number Pattern (Concentric Square) | [`pattern_22_the_number_pattern.py`](./pattern_22_the_number_pattern.py) | $O(N^2)$ | $O(1)$ |

---

## How to Run

Run any pattern script individually from the terminal:

```bash
python pattern_01_rectangular_star.py
