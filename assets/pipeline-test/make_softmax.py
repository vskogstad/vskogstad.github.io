"""Softmax of fixed logits at three temperatures.

Run: uv run --with matplotlib python assets/pipeline-test/make_softmax.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

logits = np.array([2.0, 1.0, 0.5, 0.0, -1.0])
labels = [f"tok {i}" for i in range(len(logits))]
temps = [0.5, 1.0, 2.0]
colors = ["#2a6f97", "#e07a1f", "#6a994e"]

fig, ax = plt.subplots(figsize=(7, 3.6))
width = 0.26
x = np.arange(len(logits))
for i, (t, c) in enumerate(zip(temps, colors)):
    p = np.exp(logits / t)
    p /= p.sum()
    ax.bar(x + (i - 1) * width, p, width, color=c, label=f"T = {t}")

ax.set_xticks(x, labels)
ax.set_ylabel("probability")
ax.set_ylim(0, 1)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("softmax.svg"))
