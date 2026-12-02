# fig_3_1_cliff.py  ->  fig-3-1-cliff.pdf / .png
# Figure 3.1 (7th ed.): chance that nodes which did not upgrade suffer at least one reorganization of six or more
# blocks within 2,016 blocks of activation, by enforcing hashrate share E. Exact Markov-chain calculation of the
# episode model in Section 3.4 (legacy miners rejoin the enforcing chain whenever it leads). Worst case v=1 (every
# non-enforcing block breaks the new rules) and v=0.1.
import numpy as np
import matplotlib.pyplot as plt

def p_window(E, v=1.0, k=6, N=2016):
    q = 1 - E
    idle = 1.0; ep = {}; hit = 0.0
    for _ in range(N):
        n_idle = idle * E + idle * q * (1 - v)
        n_ep = {}
        if idle * q * v: n_ep[(1, 0)] = n_ep.get((1, 0), 0) + idle * q * v
        for (b, a), p in ep.items():
            if b + 1 >= k: hit += p * q
            else: n_ep[(b + 1, a)] = n_ep.get((b + 1, a), 0) + p * q
            if a + 1 > b: n_idle += p * E
            else: n_ep[(b, a + 1)] = n_ep.get((b, a + 1), 0) + p * E
        idle, ep = n_idle, n_ep
    return hit

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Palatino Linotype", "Book Antiqua", "TeX Gyre Pagella", "DejaVu Serif"],
    "font.size": 9,
})
floor = 1e-6
E = np.linspace(0.52, 0.985, 94)
P1 = np.maximum([p_window(e, 1.0) for e in E], floor)
P2 = np.maximum([p_window(e, 0.1) for e in E], floor)

fig, ax = plt.subplots(figsize=(6.1, 3.4))
for x0, x1, c in [(0.50, 0.60, "#d9534f"), (0.60, 0.80, "#e8a33d"),
                  (0.80, 0.90, "#e6d96a"), (0.90, 1.00, "#7bb37b")]:
    ax.axvspan(x0, x1, color=c, alpha=0.13, lw=0)
ax.semilogy(E, P1, color="black", lw=1.6, label="every non-upgraded block breaks the rules (worst case)")
ax.semilogy(E, P2, color="black", lw=1.0, ls="--", label="one in ten breaks the rules")
pts = [(0.55, "P2SH 2012 · BIP-110 2025–26"), (0.80, "BIP-91 / SegWit2x NYA"),
       (0.90, "Taproot"), (0.95, "SegWit (BIP-9)")]
lead = dict(arrowstyle="-", color="#666666", lw=0.6, shrinkA=2, shrinkB=4)
pos = {0.55: (0.575, 0.08), 0.80: (0.70, 0.02), 0.90: (0.86, 2e-3), 0.95: (0.925, 1.2e-4)}
for x, lab in pts:
    y = max(p_window(x, 1.0), floor)
    ax.plot(x, y, "o", color="black", ms=4.5)
    tx, ty = pos[x]
    ax.annotate(lab, xy=(x, y), xytext=(tx, ty), fontsize=8, ha="right" if x > 0.6 else "left",
                va="center", arrowprops=lead)
htrans = ax.get_xaxis_transform()
for xc, lab in [(0.55, "reckless"), (0.70, "presumptively dangerous"), (0.945, "90% floor")]:
    ax.text(xc, 1.03, lab, transform=htrans, ha="center", va="bottom", fontsize=7.5, color="#444444", clip_on=False)
ax.set_xlim(0.50, 1.0)
ax.set_ylim(floor, 2)
ax.set_xlabel("Enforcing hashrate share at activation (E)")
ax.set_ylabel("Chance of at least one six-block\nreorg of non-upgraded nodes\nin 2,016 blocks")
ax.grid(axis="y", which="major", color="#cccccc", lw=0.4)
ax.legend(loc="lower left", fontsize=7, frameon=False)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout(rect=[0, 0, 1, 0.92])
fig.savefig("fig-3-1-cliff.pdf")
fig.savefig("fig-3-1-cliff.png", dpi=200)
print("fig 3.1 done")
