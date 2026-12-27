# Quiz 1: Affine ciphers

Problem 1 recovers an 8,116-character ciphertext over printable ASCII by frequency analysis, then confirms the key of the affine map y = (17x + 45) mod 95 + 32.

## Problem 1: frequency analysis on printable ASCII

`Problem1/main.py` counts every ciphertext character, ranks them, and maps rank i to the i-th character of a plaintext order string (space, `e`, `t`, `o`, `n`, ...). The order string is fixed in the code. Each mapped pair is then checked against y = (17x + 45) mod 95 + 32, so the mapping and the affine key agree.

**Quiz 1, Problem 1:** character frequency of the ciphertext, the input to the rank mapping. The top character `3` (16.4%) maps to space.

![Ciphertext character frequencies](Problem1/frequency_analysis.png)

Outputs: `mapping_table.txt` (cipher to plain), `all_frequencies.txt`, `decrypted_plaintext.txt` (the US Declaration of Independence).

Written parts: known-plaintext attack using the word "created"; affine key space 72 x 95 = 6,840 (phi(95) = 72); monoalphabetic key space 95!; an affine step followed by a block transposition as a design that resists frequency analysis.

## Problem 2: affine cipher over Z_n, n prime, 30 < n < 100

`Problem2/main.ipynb` lists the invertible elements of Z_30 with their inverses and brute-forces (a, b, n) against plaintext-ciphertext pairs, including pairs with a hidden digit.

| Part | Answer (from the submitted report) |
|---|---|
| Key space | (n - 1) x n |
| Key from three known pairs | a = 37, b = 58 |
| Decryption key | c = 21, d = 43 |
| Key from pairs with missing digits | a = 17, b = 5 (n = 83) |

Run: `cd Problem1 && python3 main.py`.
