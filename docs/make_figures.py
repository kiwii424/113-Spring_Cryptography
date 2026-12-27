"""Generate the README figures.

shuffle_distribution.png: runs Quiz4/Problem2 shuffle functions (1,000,000 shuffles of 4 cards each, seed 0).
mining_nonces.png: nonce counts read from Quiz2/Problem3/logger.log.
"""
import importlib.util
import random
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
BLUE, ORANGE, GRAY, TEXT = "#257de0", "#d9661f", "#9aa0a6", "#3c4043"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "axes.edgecolor": "#c8ccd0",
                     "axes.labelcolor": TEXT, "xtick.color": TEXT, "ytick.color": TEXT})


def shuffle_figure():
    spec = importlib.util.spec_from_file_location("shuffle", ROOT / "Quiz4/Problem2/main.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(0)
    naive = mod.run_simulation(mod.naive_shuffle)
    fy = mod.run_simulation(mod.fisher_yates_shuffle)
    perms = sorted(set(naive) | set(fy))
    with open(ROOT / "docs/shuffle_counts.csv", "w") as f:
        f.write("permutation,naive,fisher_yates\n")
        for p in perms:
            f.write(f"{''.join(map(str, p))},{naive[p]},{fy[p]}\n")
    x = range(len(perms))
    fig, ax = plt.subplots(figsize=(9, 3.6), dpi=200)
    w = 0.38
    ax.bar([i - w / 2 for i in x], [naive[p] for p in perms], w, color=BLUE, label="Naive shuffle")
    ax.bar([i + w / 2 for i in x], [fy[p] for p in perms], w, color=ORANGE, label="Fisher-Yates shuffle")
    ax.axhline(1_000_000 / 24, color=TEXT, lw=1.2, ls=(0, (6, 4)))
    ax.text(len(perms) - 0.5, 1_000_000 / 24 + 600, "uniform: 41,667", ha="right", va="bottom", color=TEXT, fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(["".join(map(str, p)) for p in perms], rotation=90, fontsize=8)
    ax.set_xlabel("Resulting order of cards 1-4")
    ax.set_ylabel("Count (out of 1,000,000)")
    ax.set_ylim(0, max(max(naive.values()), max(fy.values())) * 1.12)
    ax.yaxis.grid(True, color="#e8eaed", lw=1)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, loc="upper left", ncol=2)
    fig.tight_layout()
    fig.savefig(ROOT / "docs/shuffle_distribution.png", facecolor="white")
    print("naive min/max", min(naive.values()), max(naive.values()), "fy min/max", min(fy.values()), max(fy.values()))


def mining_figure():
    log = (ROOT / "Quiz2/Problem3/logger.log").read_text()
    found = {int(r): int(n, 16) + 1 for r, n in re.findall(r"\[Round (\d+) with nonce ([0-9a-f]+)\]", log)}
    free = [int(r) for r in re.findall(r"\[Round (\d+) without nonce\]", log)]
    failed = [int(r) for r in re.findall(r"\[Round (\d+)\] not found", log)]
    rounds = sorted(set(found) | set(free) | set(failed))
    fig, ax = plt.subplots(figsize=(7, 3.6), dpi=200)
    for r in rounds:
        if r in found:
            ax.bar(r, found[r], 0.5, color=BLUE)
            ax.text(r, max(found[r], 16 ** r) * 2.2, f"{found[r]:,}", ha="center", fontsize=8, color=TEXT)
        elif r in failed:
            ax.bar(r, 2 ** 32, 0.5, color="white", edgecolor=GRAY, hatch="///")
            ax.text(r, 16 ** r * 2.2, "none in 2^32", ha="center", fontsize=8, color=TEXT)
        else:
            ax.text(r, 3, "carried\nover", ha="center", fontsize=8, color=TEXT)
    ax.plot(rounds, [16 ** r for r in rounds], "o", color=ORANGE, ms=5, label="expected tries, 16^k")
    ax.set_yscale("log")
    ax.set_ylim(1, 2 ** 32 * 100)
    ax.set_xticks(rounds)
    ax.set_xlabel("Round k (hash must start with the first k digits of the ID)")
    ax.set_ylabel("Nonces tried (log scale)")
    ax.yaxis.grid(True, color="#e8eaed", lw=1)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(ROOT / "docs/mining_nonces.png", facecolor="white")
    print("found", found, "free", free, "failed", failed)


if __name__ == "__main__":
    mining_figure()
    shuffle_figure()
