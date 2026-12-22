# Cryptography Engineering (NYCU, Spring 2025)

Coursework for NYCU Cryptography Engineering: four quizzes of cipher-breaking, hashing and PKI problems in Python, and a group critique of a USENIX Security 2014 paper on password manager autofill.
Each cipher problem recovers the plaintext automatically: an affine cipher by frequency analysis (a = 17, b = 45), a Caesar cipher by index of coincidence (shift 3), and a Vigenere cipher by IC plus chi-square (key `NYCU`).

| Folder | Topics | What I implemented |
|---|---|---|
| [Quiz1](Quiz1/) | Affine cipher over printable ASCII, affine cipher over Z_n | Frequency-analysis decryptor; modular-inverse and key-search notebook |
| [Quiz2](Quiz2/) | 2FA and VPN design (written), SHA-1 dictionary attack, proof-of-work mining | SHA-1 cracker with a salted two-step search; SHA-256 miner with a per-round log |
| [Quiz3](Quiz3/) | SHA-256 vs SHA-512/256 (written), SHAKE128 stream cipher, IC, Vigenere | SHAKE128 keystream cipher; IC language check with Caesar search; Vigenere breaker |
| [Quiz4](Quiz4/) | PKI certificate chain, shuffle bias and RC4, Miller-Rabin (written) | Four-level certificate chain with `cert-go`; naive vs Fisher-Yates simulation |
| [Critique1](Critique1/) | "Password Managers: Attacks and Defenses" (USENIX Security 2014) | Group critique report; small browser demo of the paper's form-interception idea |

**Quiz 4, shuffle bias:** counts of each card order after 1,000,000 shuffles of 4 cards. The naive shuffle ranges from 31,020 to 58,568; Fisher-Yates stays between 41,263 and 42,043, close to the uniform 41,667.

![Naive vs Fisher-Yates shuffle counts](docs/shuffle_distribution.png)

**Quiz 2, proof-of-work mining:** nonces tried per round until the SHA-256 hash started with the first k digits of my student ID, against the expected 16^k. Round 8 found no hash in all 2^32 nonces.

![Nonces tried per mining round](docs/mining_nonces.png)

Run `./run.sh` to rerun the offline problems and regenerate the figures (Python 3 with matplotlib and wordsegment).

Course: Cryptography Engineering, National Yang Ming Chiao Tung University, Spring 2025 (113-2), instructor J. R. Shieh.
