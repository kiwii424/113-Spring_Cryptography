# Quiz 2: 2FA, SHA-1 dictionary attack, proof-of-work mining

Problem 3 mines a chain of SHA-256 blocks seeded by a student ID and reaches round 7 (a hash starting with the first 7 ID digits) before the 32-bit nonce space runs out in round 8.

## Problem 1 (written)

Weaknesses of 2FA (phishing of one-time codes, SIM swap, compromised TOTP device, man-in-the-middle) with mitigations (FIDO2/WebAuthn, device binding, risk checks), and a site-to-site VPN design (WireGuard) for sharing research resources between two campuses.

## Problem 2: SHA-1 dictionary attack

`Problem2/main.py` downloads the SecLists top-1,000,000 password list and compares the SHA-1 of each entry with the target hashes from the handout, printing the number of attempts. For the salted hash the handout gives the salt as a hash too, so the program first finds the list entry whose SHA-1 equals the salt, then searches sha1(salt_word + password) over the list.

## Problem 3: proof-of-work mining

`Problem3/main.py` computes preImage = sha256(student ID), then for round k searches nonces 00000000 to ffffffff until sha256(previous hash + nonce) starts with the first k digits of the ID. When a hash already matches the next round's prefix, the program logs that round "without nonce". Every round goes to `Problem3/logger.log`.

**Quiz 2, Problem 3:** nonces tried per round, read from `logger.log`, against the expected 16^k for a k-digit prefix.

![Nonces tried per mining round](../docs/mining_nonces.png)

From the log timestamps: rounds 1 to 5 finished within one second, round 6 took 19 s, round 7 took 71 s, and the full 2^32 search for round 8 took 45 minutes.

Run: `cd Quiz2 && python3 Problem3/main.py` (overwrites `logger.log`).
