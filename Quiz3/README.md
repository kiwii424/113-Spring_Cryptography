# Quiz 3: SHA-3 as a stream cipher, index of coincidence, Vigenere

Problem 3 breaks a Vigenere ciphertext with no key given: IC picks key length 4, chi-square picks each shift, and the key is `NYCU`.

| Problem | Method | Result (from running the code) |
|---|---|---|
| 1 | SHAKE128(password) as keystream, XOR with plaintext | `HELLO WORLD` round-trips |
| 2 | IC of the ciphertext, then all 25 Caesar shifts scored by common English words | IC 0.06810 (English range), shift 3 |
| 3 | Average IC of every k-th letter for k = 1 to 7; chi-square against English letter frequencies per column | key length 4 (IC 0.06837), key `NYCU`, plaintext is the US Declaration of Independence |

Problems 2 and 3 use `wordsegment` only to put spaces back into the recovered plaintext (`plaintext.txt`).

Written part of Problem 1: structure and security margin of SHA-256 vs SHA-512/256, and why the SHA-3 sponge (variable-length output) can be used as a keystream generator.

Run: `cd problem3 && python3 main.py` (same for problem1 and problem2).
