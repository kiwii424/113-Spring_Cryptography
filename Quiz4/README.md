# Quiz 4: PKI chain, shuffle bias, Miller-Rabin

Problem 2 shows the naive shuffle is biased: over 1,000,000 shuffles of 4 cards its counts per order range from 31,020 to 58,568, while Fisher-Yates stays near the uniform 41,667.

## Problem 1: certificate chain with cert-go

I generated a root CA, an intermediate CA, and a server and client certificate with the `cert-go` tool named in the handout, all with organization `NYCU-CE` (`Problem1/cfg.yml`). For each level: private key, then CSR, then certificate signed by the parent. `openssl verify` accepts both leaf certificates against the root and intermediate.

**Quiz 4, Problem 1:** the certificate chain defined in `cfg.yml`.

![Certificate chain](../docs/cert_chain.svg)

I also proposed a `--force` flag for `cert, csr, private-key` (refuse to overwrite an existing file unless `--force` is given) as a pull request to cert-go: [Alonza0314/cert-go#5](https://github.com/Alonza0314/cert-go/pull/5).

## Problem 2: naive vs Fisher-Yates shuffle

`Problem2/main.py` runs each algorithm 1,000,000 times on the deck [1, 2, 3, 4] and counts every resulting order. The naive version swaps position i with any position, which gives 4^4 = 256 equally likely swap sequences over 24 orders, so the orders cannot be equally likely.

**Quiz 4, Problem 2:** counts per card order (seed 0, rerun by `docs/make_figures.py`, counts in `docs/shuffle_counts.csv`).

![Naive vs Fisher-Yates shuffle counts](../docs/shuffle_distribution.png)

Written parts: RC4 improvements (extra shuffling after KSA, dropping early PRGA output), and why Miller-Rabin cannot factor an RSA modulus.

Run: `cd Problem2 && python3 main.py`.
